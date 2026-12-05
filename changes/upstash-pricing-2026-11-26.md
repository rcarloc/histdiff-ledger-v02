# Upstash Budget Cap Throttling and Prod Pack Eligibility 2026

On 2026-11-26, Upstash's pricing FAQ at https://upstash.com/pricing changed two policies. Budget-cap overages previously always triggered rate limiting; now total cost remains capped, but rate limiting applies only to budgets under $1,000. Prod Pack eligibility moved from any plan except Free to any paid plan (Pay as You Go or Fixed) on a global database.

## Verified Spec Changes (2026-11-26 -> 2026-11-26)

- Budget-cap overage outcome: "your database will be rate limited and your total cost will not exceed the chosen budget" -> "your total cost will not exceed the chosen budget"
- Budget-cap rate limiting: all over-budget databases rate limited -> only databases with budgets under $1,000 rate limited
- Prod Pack eligibility: any plan except the Free tier -> any paid plan (Pay as You Go or Fixed) on a global database

## Context & Practical Impact

The change gives pay-as-you-go users with budgets of $1,000 or more headroom: spending stays capped, but databases are no longer promised rate limiting when the cap is reached, so sustained traffic may continue until the budget ceiling. Smaller budgets retain throttling protection. Prod Pack, which includes the uptime SLA, SOC 2 Type 2 report, advanced monitoring, multi-zone high availability, and encryption at rest, is now limited to paid global databases rather than all non-Free plans, excluding regional paid deployments under the new wording. No list prices changed.

## Sources & Verification

- **Official URL:** https://upstash.com/pricing
- **Earlier Snapshot (2026-11-26T05:04:26+00:00):** `SHA256 13fe2d9347eb12649b63223f2bbc8d45b039eb8c17b1fe2c839944743b04f5cf`
- **Later Snapshot (2026-11-26T22:05:44+00:00):** https://web.archive.org/web/20260705151239id_/https://upstash.com/pricing (CDX `6OMQMVKYMIM76JSL5FPDDPAEYBNJH7R3`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=upstash-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/upstash-pricing-2026-11-26.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
