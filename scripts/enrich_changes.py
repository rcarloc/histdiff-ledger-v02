"""Lightweight AutoGEO enrichment runner (flash drafter -> 0-token linter -> pro reviewer)."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRESH_PATH = ROOT / "data" / "fresh-changes.json"

DEFAULT_DRAFTER = os.environ.get("HISTDIFF_DRAFTER_MODEL", "opencode-go/deepseek-v4.1-flash")
DEFAULT_REVIEWER = os.environ.get("HISTDIFF_REVIEWER_MODEL", "opencode-go/deepseek-v4-pro")

HYPE_RE = re.compile(r"\b(?:revolutionary|game[- ]changer|exciting|amazing|incredible|unbeatable|best[- ]in[- ]class)\b", re.I)
BOILERPLATE_RE = re.compile(r"\b(?:cookie|subscribe|sign in|add to cart|privacy policy|all rights reserved)\b", re.I)
PRICE_NUM_RE = re.compile(r"\$([0-9][0-9,]*(?:\.[0-9]+)?)")


def resolve_opencode_exe() -> str:
    exe = shutil.which("opencode")
    if not exe:
        raise RuntimeError("opencode CLI not found in PATH.")
    p = Path(exe)
    native = p.parent / "node_modules" / "@opencode" / "cli" / "bin" / "opencode.exe"
    return str(native) if native.exists() else exe


def call_opencode(exe: str, model: str, prompt: str, timeout: int = 90) -> str:
    single_line = " ".join(prompt.splitlines()).strip()
    proc = subprocess.run(
        [exe, "run", "--archived", "-m", model, "--format", "json", single_line],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"opencode exit={proc.returncode}: {proc.stderr.strip()[:200]}")
    chunks: list[str] = []
    for line in proc.stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "text":
            txt = (ev.get("part") or {}).get("text")
            if txt:
                chunks.append(txt)
    if not chunks:
        raise RuntimeError(f"No text output from opencode ({model}): {proc.stdout[:250]}")
    return "\n".join(chunks).strip()


def extract_json_obj(raw: str) -> dict:
    txt = raw.strip()
    if "```" in txt:
        m = re.search(r"```(?:json)?\s*(\{.*\})\s*```", txt, re.S)
        if m:
            txt = m.group(1)
    start = txt.find("{")
    end = txt.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError(f"No JSON object found in: {raw[:200]}")
    return json.loads(txt[start : end + 1])


def lint_draft(draft: dict, unified_diff: str) -> list[str]:
    errors: list[str] = []
    if not isinstance(draft.get("material"), bool):
        errors.append("missing boolean 'material'")
    for key in ("headline", "summary", "context"):
        if not isinstance(draft.get(key), str) or not draft[key].strip():
            errors.append(f"missing non-empty '{key}'")
    bullets = draft.get("bullets")
    if not isinstance(bullets, list) or not all(isinstance(b, str) and b.strip() for b in bullets):
        errors.append("'bullets' must be a list of non-empty strings")
        bullets = []

    joined = " ".join([draft.get("headline", ""), draft.get("summary", ""), draft.get("context", ""), *bullets])
    if "!" in joined:
        errors.append("exclamation mark forbidden")
    if HYPE_RE.search(joined):
        errors.append("promotional hype word detected")
    if BOILERPLATE_RE.search(joined):
        errors.append("web boilerplate detected")

    if draft.get("material") is True:
        if len(draft.get("summary", "").split()) < 20:
            errors.append("summary < 20 words")
        if len(draft.get("context", "").split()) < 30:
            errors.append("context < 30 words")
        if len(bullets) < 1:
            errors.append("material draft needs >= 1 bullet")
        diff_digits = unified_diff.replace(",", "")
        for p in PRICE_NUM_RE.findall(draft.get("summary", "") + " " + " ".join(bullets)):
            p_norm = p.replace(",", "")
            if p_norm not in diff_digits:
                errors.append(f"price ${p} not grounded in unified_diff")
    return errors


def build_drafter_prompt(evidence: dict, feedback: str = "") -> str:
    ev_json = json.dumps(evidence, ensure_ascii=True, separators=(",", ":"))
    extra = f" Fix prior rejection: {feedback}" if feedback else ""
    return (
        "You are a neutral technical analyst writing AutoGEO change briefs strictly from a Wayback/HTML diff JSON. "
        "Reply ONLY with valid JSON having keys: material (bool), headline (6-12 word telegraphic entity+attribute+year string), "
        "summary (35-75 words neutral upfront answer with exact before/after delta, dates, and URL; no exclamation marks or truncated quotes), "
        "bullets (array of 2-5 concise factual before->after spec changes grounded in diff), "
        "context (50-95 words cohesive neutral paragraph on practical developer/buyer impact and trade-offs). "
        "Set material=false ONLY if diff is purely cosmetic marketing, testimonials, navigation, or a date-only update with zero pricing, quota, limit, model, API, or policy change."
        f"{extra} LEDGER_JSON={ev_json}"
    )


def build_reviewer_prompt(evidence: dict, draft: dict) -> str:
    ev_json = json.dumps(evidence, ensure_ascii=True, separators=(",", ":"))
    dr_json = json.dumps(draft, ensure_ascii=True, separators=(",", ":"))
    return (
        "You are a strict fact-checker. Compare DRAFT_JSON against LEDGER_JSON only. "
        "Approve ONLY if every number, price, limit, model name, date, and claim in DRAFT_JSON is grounded in LEDGER_JSON, "
        "material classification is accurate (pricing/limit/quota/model/policy changes must be material=true), and tone is neutral with no hype. "
        'Reply ONLY with JSON: {"approved": true/false, "reason": "short reason"}. '
        f"LEDGER_JSON={ev_json} DRAFT_JSON={dr_json}"
    )


def enrich_entry(exe: str, entry: dict, drafter: str, reviewer: str) -> tuple[str, dict | None]:
    evidence = {
        "name": entry["name"],
        "category": entry.get("category", "Docs/Pricing"),
        "url": entry["url"],
        "timestamp_a": entry["timestamp_a"][:10],
        "timestamp_b": entry["timestamp_b"][:10],
        "wayback_a": (entry.get("wayback_a") or {}).get("cdx_digest"),
        "wayback_b": (entry.get("wayback_b") or {}).get("cdx_digest"),
        "unified_diff": entry["unified_diff"][:2800],
    }
    feedback = ""
    for attempt in range(1, 3):
        try:
            raw_draft = call_opencode(exe, drafter, build_drafter_prompt(evidence, feedback))
            draft = extract_json_obj(raw_draft)
        except Exception as exc:
            feedback = f"Invalid JSON output: {exc}"
            continue

        lint_errs = lint_draft(draft, entry["unified_diff"])
        if lint_errs:
            feedback = "; ".join(lint_errs)
            continue

        try:
            raw_rev = call_opencode(exe, reviewer, build_reviewer_prompt(evidence, draft))
            rev = extract_json_obj(raw_rev)
        except Exception as exc:
            feedback = f"Reviewer parse error: {exc}"
            continue

        if rev.get("approved") is True:
            return "approved", {
                "material": bool(draft["material"]),
                "headline": draft["headline"].strip(),
                "summary": draft["summary"].strip(),
                "bullets": [b.strip() for b in draft["bullets"][:5]],
                "context": draft["context"].strip(),
                "drafter_model": drafter,
                "reviewer_model": reviewer,
                "attempts": attempt,
            }
        feedback = str(rev.get("reason", "Rejected by reviewer"))[:200]

    return "fallback", None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--drafter", default=DEFAULT_DRAFTER)
    parser.add_argument("--reviewer", default=DEFAULT_REVIEWER)
    parser.add_argument("--limit", type=int, default=0, help="Max un-enriched entries to process (0 = all).")
    parser.add_argument("--workers", type=int, default=4, help="Parallel opencode workers.")
    parser.add_argument("--retry-fallback", action="store_true")
    args = parser.parse_args()

    exe = resolve_opencode_exe()

    entries = json.loads(FRESH_PATH.read_text(encoding="utf-8"))
    todo: list[int] = []
    for idx, entry in enumerate(entries):
        status_now = entry.get("autogeo_status")
        if entry.get("autogeo") and status_now == "approved":
            continue
        if status_now == "fallback" and not args.retry_fallback:
            continue
        todo.append(idx)
        if args.limit and len(todo) >= args.limit:
            break

    approved = 0
    fallback = 0
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futs = {
            pool.submit(enrich_entry, exe, entries[idx], args.drafter, args.reviewer): idx
            for idx in todo
        }
        for fut in as_completed(futs):
            idx = futs[fut]
            entry = entries[idx]
            try:
                status, ag = fut.result()
            except Exception as exc:
                status, ag = "fallback", None
                print(f"[{idx+1}/{len(entries)}] ERROR {entry['slug']}: {exc}", flush=True)
            entry["autogeo_status"] = status
            if ag is not None:
                entry["autogeo"] = ag
                approved += 1
                print(
                    f"[{idx+1}/{len(entries)}] APPROVED {entry['slug']} "
                    f"(mat={ag['material']}, tries={ag['attempts']}): {ag['headline']}",
                    flush=True,
                )
            else:
                fallback += 1
                print(f"[{idx+1}/{len(entries)}] FALLBACK {entry['slug']}", flush=True)
            FRESH_PATH.write_text(json.dumps(entries, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"Enrichment finished: processed={len(todo)}, approved={approved}, fallback={fallback}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
