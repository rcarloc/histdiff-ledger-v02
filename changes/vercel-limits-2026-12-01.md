# Vercel adds Drive write limits across plans in 2026

Vercel's limits page added Drive filesystem write quotas between 26 November and 1 December 2026; these plan-specific rows were not present before. Hobby is now listed at 60 writes per minute, Pro at 300, and Enterprise at 600, with 60 also shown in each row's adjacent numeric column. Existing read and deletion rows are unchanged. https://vercel.com/docs/limits

## Verified Spec Changes (2026-11-26 -> 2026-12-01)

- Drive filesystem writes per minute, Hobby: not listed -> 60; second value 60.
- Drive filesystem writes per minute, Pro: not listed -> 300; second value 60.
- Drive filesystem writes per minute, Enterprise: not listed -> 600; second value 60.
- New note added: a drive takes one write at a time.

## Context & Practical Impact

The new rows give developers explicit per-plan write ceilings for Vercel Drive, making capacity planning more predictable than when writes were undocumented. Hobby users face the tightest allowance at 60 writes per minute, while Pro and Enterprise receive 300 and 600 respectively. The added note that a drive accepts one write at a time introduces a serialization constraint that can bottleneck concurrent jobs before the minute quota is reached, so teams may need batching, queueing, or higher plans.

## Sources & Verification

- **Official URL:** https://vercel.com/docs/limits
- **Earlier Snapshot (2026-11-26T04:13:05+00:00):** `SHA256 6d3f0e3479d532bd665e65ddf19b1294198eb31b38ba3733be84e4a3cc307bc5`
- **Later Snapshot (2026-12-01T16:46:26+00:00):** https://web.archive.org/web/20261201164633id_/https://vercel.com/docs/limits (CDX `5XT2ER5GIM35DASXFF35NX6YURO5B2V4`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=vercel-limits
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/vercel-limits-2026-12-01.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
