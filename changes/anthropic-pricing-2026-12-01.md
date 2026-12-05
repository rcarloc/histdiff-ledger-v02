# Anthropic adds Google Workspace beta, tax to Enterprise seat pricing 2026

Between 2026-11-26 and 2026-12-01, Anthropic's pricing page (https://www.anthropic.com/pricing) added a "Claude for Google Workspace (beta)" row to its plan comparison tables and changed Enterprise seat pricing from "US$20/seat/month, billed annually" to "US$20/seat/month + tax, billed annually," with the matching FAQ answer updated. The base seat price and 20-seat minimum are unchanged.

## Verified Spec Changes (2026-11-26 -> 2026-12-01)

- Enterprise seat price: "US$20/seat/month, billed annually" -> "US$20/seat/month + tax, billed annually"
- Enterprise FAQ answer: "$20 per seat per month plus usage billed at API rates" -> "$20 per seat per month + tax, plus usage billed at API rates"
- Plan comparison table: no Google Workspace row -> "Claude for Google Workspace (beta)" row added, marked No/Yes/Yes/Yes in first table
- Second comparison table: no Google Workspace row -> "Claude for Google Workspace (beta)" added with Yes/Yes/Yes, placed above the Microsoft 365 row
- Microsoft 365 integration row retained unchanged immediately after the new Workspace entries

## Context & Practical Impact

For buyers, the Enterprise floor is no longer a clean $20 per seat: applicable sales tax or VAT is now explicitly added on top of the annual seat fee, so effective cost rises by the local tax rate and existing quotes should be re-checked. The new "Claude for Google Workspace (beta)" comparison row signals a Workspace integration now available on listed plans, relevant to procurement and IT rollout planning, but the beta label means stability, support and SLA terms may still change. Microsoft 365 support is unchanged.

## Sources & Verification

- **Official URL:** https://www.anthropic.com/pricing
- **Earlier Snapshot (2026-11-26T04:13:05+00:00):** `SHA256 a8769b21b1a47a7c46c38d5c6ffabaaf245c798e74fa84f52d3250a0f1e6b29c`
- **Later Snapshot (2026-12-01T03:31:08+00:00):** https://web.archive.org/web/20250916142141id_/https://www.anthropic.com/pricing (CDX `WWXF5QRMG6HQXLVFMYKIEE66T7OKGPYI`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=anthropic-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/anthropic-pricing-2026-12-01.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
