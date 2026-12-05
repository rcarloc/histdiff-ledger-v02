# Fly.io removes Fly Postgres cost guidance in 2026

Fly.io's pricing documentation removed its “Unsupported Products” guidance for unmanaged Fly Postgres between the 2026-11-26 snapshots. Before, the section stated preset configurations cost about $2/month for a single-node dev cluster and $82–$164/month for a three-node production cluster; after, that section and those figures are absent. The page URL is https://fly.io/docs/about/pricing/.

## Verified Spec Changes (2026-11-26 -> 2026-11-26)

- Unsupported Products section present -> removed from the pricing page
- Unmanaged Fly Postgres subsection -> deleted entirely
- Preset cost guidance of ~$2/month single-node dev and $82–$164/month three-node production -> no longer shown
- Note that Fly Postgres uses standard Machine and volume pricing -> removed

## Context & Practical Impact

The deletion reduces visibility into expected Fly Postgres spend, particularly for teams still running unmanaged clusters or evaluating migrations. Because the removed text tied Postgres costs to standard Machine and volume rates, buyers lose a quick planning reference and must calculate costs from component pricing or seek support. Fly.io keeps the page focused on supported offerings, but the trade-off is less upfront transparency for an unsupported product that may still exist in legacy environments; no supported-product prices, quotas, APIs, or policies changed in the diff.

## Sources & Verification

- **Official URL:** https://fly.io/docs/about/pricing/
- **Earlier Snapshot (2026-11-26T04:13:05+00:00):** `SHA256 5119dd665548a2c9f7aa1088feaff2e8b480996bf2582c38ccce7a226a6286a3`
- **Later Snapshot (2026-11-26T22:05:44+00:00):** https://web.archive.org/web/20260917184311id_/https://fly.io/docs/about/pricing/ (CDX `CSWQXVNPSDLOU7JCZKGCLSYJOF7G2ZB3`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=fly-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/fly-pricing-2026-11-26.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
