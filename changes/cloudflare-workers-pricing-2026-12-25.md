# Cloudflare Workers Pricing change (2026-12-25)

On 2026-12-25, Cloudflare Workers Pricing changed wording from "Storage billing for SQLite-backed Durable Objects will be enabled in January 2026, with a " to "On Workers Paid, SQLite rows read, rows written, and stored data are billed after included".

## Verified Spec Changes (2026-12-21 -> 2026-12-25)

- Removed (2026-12-21): Storage billing for SQLite-backed Durable Objects will be enabled in January 2026, with a target date of January 7, 2026 (no earlier). Only SQLite storage usage on and after the bi
- Removed (2026-12-21): For example, inserting 10,000 vectors of 768 dimensions each, and querying those 1,000 times per day (30,000 times per month) would be calculated as ((30,000 + 10,000) * 768) = 30,
- Added (2026-12-25): On Workers Paid, SQLite rows read, rows written, and stored data are billed after included usage. Workers Free has separate storage limits. For current allowances and rates, refer 
- Added (2026-12-25): For example, an index with 10,000 vectors of 768 dimensions each and 30,000 queries in a month uses (30,000 + 10,000) * 768 = 30,720,000 queried dimensions and 10,000 * 768 = 7,680

## Sources & Verification

- **Official URL:** https://developers.cloudflare.com/workers/platform/pricing/
- **Earlier Snapshot (2026-12-21T06:33:15+00:00):** https://web.archive.org/web/20261219170804id_/https://developers.cloudflare.com/workers/platform/pricing/ (CDX `SP7UYUQK43OVCV7V6G7PQUNZHRU7LOVC`)
- **Later Snapshot (2026-12-25T19:10:47+00:00):** https://web.archive.org/web/20261225191054id_/https://developers.cloudflare.com/workers/platform/pricing/ (CDX `VWBAANVJS73CTJTGQTWNMCB5FJWSL2SX`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=cloudflare-workers-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/cloudflare-workers-pricing-2026-12-25.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
