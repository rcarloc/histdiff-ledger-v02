# OpenAI moves three Nov 30, 2026 API shutdowns to past deprecations

Between 2026-11-26 and 2026-12-01, OpenAI's deprecations page (https://platform.openai.com/docs/deprecations) moved three scheduled Nov 30, 2026 shutdowns out of the active "Feature and endpoint deprecations" table and into "Past deprecations": /v1/prompts, Evals (API, dashboard, graders), and Agent Builder. Active rows for that date dropped from three to zero; the earliest remaining active deprecation is Dec 15, 2026.

## Verified Spec Changes (2026-11-26 -> 2026-12-01)

- /v1/prompts and reusable prompt objects: active status "Deprecated" -> listed under Past deprecations; shutdown Nov 30, 2026, replacement "Move prompts into code".
- Evals: active row "Evals dashboard, API, and graders" (Read-only) -> past row "Evals API and dashboard, Datasets, prompt optimizer, and graders"; replacements Promptfoo and fine-tuning.
- Agent Builder: active status "Deprecated" -> past deprecation with replacement Agents SDK or ChatGPT Workspace Agents; the "ChatKit remains available" note no longer appears.
- Active deprecations table: three Nov 30, 2026 rows removed -> now starts at Dec 15, 2026 self-serve fine-tuning job creation (Restricted access).

## Context & Practical Impact

The page update confirms the Nov 30, 2026 shutdowns are now effective rather than merely scheduled, so any integration still calling /v1/prompts, the Evals API, or Agent Builder endpoints should already be failing. Teams must inline prompts, move eval workflows to Promptfoo or fine-tuning graders, and rebuild agents on the Agents SDK or Workspace Agents; the revised Evals entry also names Datasets and the prompt optimizer, widening migration scope. No pricing, quota, or model changes appear.

## Sources & Verification

- **Official URL:** https://platform.openai.com/docs/deprecations
- **Earlier Snapshot (2026-11-26T05:04:26+00:00):** `SHA256 e7d62898028cd472975eeaaa2fe790c3ae2eebf432b5b69d98b59cf5de66b769`
- **Later Snapshot (2026-12-01T03:31:08+00:00):** `SHA256 c8ac64bb0734a0574bb500a0123a3f8c7e9ac1f31820819a5770fca6766432a0`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=openai-deprecations
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/openai-deprecations-2026-12-01.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
