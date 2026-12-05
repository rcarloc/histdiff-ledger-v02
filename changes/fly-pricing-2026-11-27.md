# Fly.io Managed Postgres Developer plan cuts sample app cost 2026

On 2026-11-27 Fly.io's pricing page (https://fly.io/docs/about/pricing/) replaced the Managed Postgres Basic-plan sample with a Developer plan at $4.00 per month including storage, down from $38.00 plus $0.28 per GB. The sample small-app total fell from $43.67 to $9.39, and the stated monthly cost for a small web app with Managed Postgres dropped from about $44 to about $9.

## Verified Spec Changes (2026-11-26 -> 2026-11-27)

- Managed Postgres Basic plan at $38.00/month -> Developer plan at $4.00/month with storage included
- Separate 1GB Managed Postgres storage line at $0.28 -> removed, storage bundled into the Developer plan
- Sample app total $43.67 -> $9.39
- Stated small web app with Managed Postgres cost about $44/month -> about $9/month
- No plan detail -> Developer plan described as two-node cluster, up to 5GB storage, 20 connections, pausing after 15 minutes without client connections

## Context & Practical Impact

The shift reframes Fly.io's cheapest Managed Postgres option: the Developer plan bundles storage into a $4.00 monthly price, cutting the illustrative stack from $43.67 to $9.39 and roughly matching the page's new $9 headline. Developers trading down gain a two-node cluster with up to 5GB storage and 20 connections, but the database pauses after 15 minutes without client connections; apps needing more storage, connections, pooling, always-on availability, or 10-day backups still move to Basic at $38.00 plus $0.28 per GB, about $44 in the same example.

## Sources & Verification

- **Official URL:** https://fly.io/docs/about/pricing/
- **Earlier Snapshot (2026-11-26T22:05:44+00:00):** https://web.archive.org/web/20260917184311id_/https://fly.io/docs/about/pricing/ (CDX `CSWQXVNPSDLOU7JCZKGCLSYJOF7G2ZB3`)
- **Later Snapshot (2026-11-27T21:48:03+00:00):** `SHA256 28b8433218a084492d056c691dbf49df98169f84a720ed15663466344cdcb753`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=fly-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/fly-pricing-2026-11-27.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
