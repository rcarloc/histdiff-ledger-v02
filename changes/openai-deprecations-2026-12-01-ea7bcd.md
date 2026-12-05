# OpenAI deprecations: gpt-image-1 family retired, gpt-6.2-sol replaces gpt-6.1-sol 2026

On 2026-12-01, OpenAI's deprecations page removed three gpt-image-1 family rows from Upcoming deprecations and added them to Past deprecations, confirming their Dec 1, 2026 shutdown. Recommended replacement targets shifted from gpt-6.1-sol to gpt-6.2-sol for gpt-5, gpt-5-pro, o3, and o3-pro, while gpt-5.3-codex and gpt-5.1 moved from gpt-6-sol to gpt-6.2-sol. Source: https://platform.openai.com/docs/deprecations

## Verified Spec Changes (2026-12-01 -> 2026-12-01)

- Upcoming deprecations: gpt-image-1-mini, gpt-image-1.5/-2025-12-16, and chatgpt-image-latest rows removed -> re-listed under Past deprecations with Dec 1, 2026 shutdown complete
- gpt-5 / gpt-5-2025-08-07 recommended replacement: gpt-6.1-sol -> gpt-6.2-sol
- gpt-5-pro / gpt-5-pro-2025-10-06 replacement: gpt-6.1-sol (reasoning.mode: pro) -> gpt-6.2-sol (reasoning.mode: pro)
- o3 / o3-2025-04-16 and o3-pro / o3-pro-2025-06-10 replacement: gpt-6.1-sol -> gpt-6.2-sol
- gpt-5.3-codex and gpt-5.1 / gpt-5.1-2025-11-13 replacement: gpt-6-sol -> gpt-6.2-sol

## Context & Practical Impact

Developers pinned to gpt-image-1-mini, gpt-image-1.5, or chatgpt-image-latest now face a completed shutdown as of Dec 1, 2026, so any remaining traffic to those IDs will fail and should move to gpt-image-2.6-sunburst or gpt-image-2.6-flare. On the reasoning side, most recommended targets consolidate on gpt-6.2-sol, replacing gpt-6.1-sol and gpt-6-sol, which simplifies long-term migration but requires revalidating prompts, evals, and cost estimates. Note gpt-5-mini and gpt-5-nano still point to gpt-6.1-terra and gpt-6-luna, splitting stacks across three families.

## Sources & Verification

- **Official URL:** https://platform.openai.com/docs/deprecations
- **Earlier Snapshot (2026-12-01T03:31:08+00:00):** `SHA256 c8ac64bb0734a0574bb500a0123a3f8c7e9ac1f31820819a5770fca6766432a0`
- **Later Snapshot (2026-12-01T16:46:26+00:00):** `SHA256 ea7bcd0df0ee753b85685b7dd5b1f59d12963b3e05be02cb261f71a1bf997dc3`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=openai-deprecations
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/openai-deprecations-2026-12-01-ea7bcd.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
