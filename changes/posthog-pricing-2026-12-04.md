# PostHog Replay Vision Credits Cut 2500 to 1000 in 2026

Between 3 and 4 December 2026, the PostHog pricing page (https://posthog.com/pricing) changed the Replay Vision allocation in two plan blocks from 2,500 credits, stated as worth $25, to 1,000 credits, stated as worth $10 — a reduction of 1,500 credits, with stated worth falling from $25 to $10. The adjacent PostHog Desktop Beta line stayed at 2,000 credits worth $20.

## Verified Spec Changes (2026-12-03 -> 2026-12-04)

- Replay Vision allocation cut from 2,500 credits to 1,000 credits in the first pricing block.
- Stated worth of those Replay Vision credits changed from $25 to $10.
- The identical Replay Vision change repeats in a second plan block on the same page.
- PostHog Desktop Beta line unchanged at 2,000 credits (worth $20) in both blocks.
- Ingestion allowance listed immediately above Replay Vision unchanged at 10 GB ingested.

## Context & Practical Impact

The alteration appears in two separate plan blocks, so buyers comparing tiers should re-check which plans include Replay Vision before budgeting session-replay experiments. Cutting the credit pool by 60% while the Desktop Beta allowance stays at 2,000 credits narrows headroom for high-volume replay capture, and the lower stated worth signals a smaller effective budget rather than a price rise. No other limits, models, APIs or policies in the visible diff changed, so the practical effect is confined to replay usage planning.

## Sources & Verification

- **Official URL:** https://posthog.com/pricing
- **Earlier Snapshot (2026-12-03T15:35:01+00:00):** `SHA256 643015647da4828b4b5ad26a506f13bc3a4bb94d7bb2f6e8c754c25c43006d9d`
- **Later Snapshot (2026-12-04T21:20:17+00:00):** https://web.archive.org/web/20261204212031id_/https://posthog.com/pricing (CDX `EOFNI35ND2MLMKM3FV3LDDOS7J3QTUK6`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=posthog-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/posthog-pricing-2026-12-04.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
