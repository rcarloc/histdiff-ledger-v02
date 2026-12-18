# Cloudflare Workers Limits change (2026-12-18)

On 2026-12-18, Cloudflare Workers Limits changed wording from "When a Worker exceeds its CPU time limit, Cloudflare returns Error 1102 to the client with" to "When a Worker exceeds its CPU time limit, Cloudflare returns Error 1102 to the client with".

## Verified Spec Changes (2026-12-16 -> 2026-12-18)

- Removed (2026-12-16): When a Worker exceeds its CPU time limit, Cloudflare returns Error 1102 to the client with the message Worker exceeded resource limits . In the dashboard, this appears as Exceeded 
- Removed (2026-12-16): When a Worker exceeds its memory limit, Cloudflare returns Error 1102 to the client with the message Worker exceeded resource limits . In the dashboard, this appears as Exceeded Me
- Removed (2026-12-16): Under Metrics , select Errors > Invocation Statuses and examine Exceeded Memory .
- Added (2026-12-18): When a Worker exceeds its CPU time limit, Cloudflare returns Error 1102 to the client with the message Worker exceeded resource limits . In the dashboard, this appears as Exceeded 
- Added (2026-12-18): When a Worker exceeds its memory limit, Cloudflare returns Error 1102 to the client with the message Worker exceeded resource limits . In the dashboard, this appears as Exceeded me
- Added (2026-12-18): Go to Metrics . In the Errors by outcome panel, review Exceeded memory limit .

## Sources & Verification

- **Official URL:** https://developers.cloudflare.com/workers/platform/limits/
- **Earlier Snapshot (2026-12-16T06:18:55+00:00):** https://web.archive.org/web/20261216061910id_/https://developers.cloudflare.com/workers/platform/limits/ (CDX `AP3TVCCDRSM3M33ZIZEFJN5JUPHSEKGL`)
- **Later Snapshot (2026-12-18T05:58:57+00:00):** `SHA256 665cc988143f53fcde3a8046dbf4ffea7b08719d5635c08fc827ea2320db8f48`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=cloudflare-workers-limits
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/cloudflare-workers-limits-2026-12-18.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
