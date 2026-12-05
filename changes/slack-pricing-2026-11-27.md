# Slack Enterprise+ $45 annual price replaced by sales contact 2026

Slack's pricing page changed between November 26 and November 27, 2026: the Enterprise+ plan no longer shows "$45 USD per user / month, when paying annually" and instead displays "Contact sales for pricing" at https://slack.com/pricing. The surrounding Enterprise+ positioning and "Contact Sales" call to action remain, but the public annual per-user rate is no longer available on the page.

## Verified Spec Changes (2026-11-26 -> 2026-11-27)

- Enterprise+ annual price display: "$45 USD per user / month, when paying annually" -> "Contact sales for pricing"
- Enterprise+ pricing transparency: published annual per-user rate -> sales-quote requirement

## Context & Practical Impact

Buyers evaluating Slack Enterprise+ can no longer budget from a published annual rate and must contact sales for a quote, adding procurement friction and uncertainty before comparison. Developers integrating or documenting plan capabilities see no API or feature change in this snippet; the edit is commercial rather than technical. The trade-off is less transparent list pricing in exchange for potentially negotiated terms, so teams should confirm seat minimums, contract length, and any volume discounts directly with Slack.

## Sources & Verification

- **Official URL:** https://slack.com/pricing
- **Earlier Snapshot (2026-11-26T04:28:51+00:00):** https://web.archive.org/web/20261122143633id_/https://slack.com/pricing (CDX `TSNRM2KR3OR2CLUQRTGERI4J6VWMOR4B`)
- **Later Snapshot (2026-11-27T21:48:03+00:00):** https://web.archive.org/web/20261127051547id_/https://slack.com/pricing (CDX `BZWSAZZ546Y43WXQIHG5N4YVRFVSFTAD`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=slack-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/slack-pricing-2026-11-27.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
