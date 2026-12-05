# Workers Logs pricing shifts to Observability model December 2026

On December 3, 2026, Cloudflare's Workers pricing page replaced the standalone Workers Logs table (Free: 200,000 events/day, 3-day retention; Paid: 20M/month included, +$0.60 per additional million, 7-day retention) with Cloudflare Observability pricing effective December 1, 2026. Ingestion and storage allowances now pool across included products at the account level; Enterprise contracts hold until renewal. Source: https://developers.cloudflare.com/workers/platform/pricing/

## Verified Spec Changes (2026-11-26 -> 2026-12-03)

- Free tier: 200,000 log events/day with 3-day retention -> removed; allowances now follow Observability pricing shared at account level
- Paid tier: 20M events/month included plus $0.60 per additional million, 7-day retention -> replaced by pooled Observability ingestion and storage allowances
- Effective-date wording: 'Beginning December 1, 2026, Workers Logs will use...' -> 'This pricing applies starting December 1, 2026'
- Enterprise clause added: existing customers retain contract terms until renewal
- Documentation references expanded from Workers Logs billing to the Observability pricing example

## Context & Practical Impact

Developers and buyers can no longer budget Workers Logs from a fixed per-day free cap or a per-million overage rate; spend now depends on pooled account-level ingestion and storage shared with other Observability products, raising forecasting uncertainty but potentially lowering costs for accounts already paying for Observability. The December 1, 2026 effective date means new invoices follow the pooled model, while Enterprise buyers keep prior terms until renewal, so contract timing and volume mix matter for cost planning.

## Sources & Verification

- **Official URL:** https://developers.cloudflare.com/workers/platform/pricing/
- **Earlier Snapshot (2026-11-26T04:13:05+00:00):** `SHA256 fa8ea006b7a47d42f46b1b842b0bf9c4c76723f440b31a3b76b9b48ef4ebd90e`
- **Later Snapshot (2026-12-03T15:35:01+00:00):** https://web.archive.org/web/20261203153509id_/https://developers.cloudflare.com/workers/platform/pricing/ (CDX `NUOPHHSOJYD6X4ZCNGCF6U25WTHHQGF5`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=cloudflare-workers-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/cloudflare-workers-pricing-2026-12-03.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
