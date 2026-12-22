# Cloudflare Workers Limits change (2026-12-22)

On 2026-12-22, Cloudflare Workers Limits changed wording from "Increase the CPU time limit - On the Workers Paid plan, you can raise the limit from the d" to "Redeploy after a Workers Paid upgrade".

## Verified Spec Changes (2026-12-18 -> 2026-12-22)

- Removed (2026-12-18): Increase the CPU time limit - On the Workers Paid plan, you can raise the limit from the default 30 seconds up to 5 minutes (300,000 ms). Set this in your Wrangler configuration or
- Removed (2026-12-18): On the Workers Paid plan, you can increase the maximum CPU time from the default 30 seconds to 5 minutes (300,000 ms).
- Added (2026-12-22): Redeploy after a Workers Paid upgrade
- Added (2026-12-22): Cloudflare sets the default CPU time limit on each Worker version at upload time, based on your account plan at that moment. Versions deployed before you upgrade from Workers Free 
- Added (2026-12-22): Redeploy after a Workers Paid upgrade - If the serving Worker version predates your upgrade, deploy a new version (for example, run npx wrangler deploy ) and retest before investig

## Sources & Verification

- **Official URL:** https://developers.cloudflare.com/workers/platform/limits/
- **Earlier Snapshot (2026-12-18T05:58:57+00:00):** `SHA256 665cc988143f53fcde3a8046dbf4ffea7b08719d5635c08fc827ea2320db8f48`
- **Later Snapshot (2026-12-22T07:07:48+00:00):** https://web.archive.org/web/20261222070803id_/https://developers.cloudflare.com/workers/platform/limits/ (CDX `HC4C5TPXPUVPXARHJKODUZD5R64Z4FGJ`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=cloudflare-workers-limits
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/cloudflare-workers-limits-2026-12-22.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
