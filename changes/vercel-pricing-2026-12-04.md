# Vercel Pricing Adds $200 Priority Projects, Raises Firewall Limits 2026

Between 2026-11-26 and 2026-12-04, Vercel's pricing page (https://vercel.com/pricing) adds a Priority Projects add-on at $200 per project per month and Page Integrity at $2 per 1,000 views. Higher Firewall Limits rise from 100 rules / 100 IPs / 30 bypasses to 500 rules / 500 IPs / 200 bypasses. Unverified Bot Visibility & Rules, Firewall & Bot Anomaly Alerts and Traffic Sources were added with '-' values, not 'Custom'. No earlier Wayback snapshot existed.

## Verified Spec Changes (2026-11-26 -> 2026-12-04)

- Priority Projects add-on: absent in prior excerpt -> added at $200 / project / month, paired with a separate 'Custom' cell
- Higher Firewall Limits: 100 rules / 100 IPs / 30 bypasses -> 500 rules / 500 IPs / 200 bypasses
- Page Integrity: absent -> listed at $2 per 1,000 views, paired with a separate 'Custom' cell
- Unverified Bot Visibility & Rules, Firewall & Bot Anomaly Alerts and Traffic Sources (managed ruleset & conditions): absent -> added rows whose newest value is '-', not 'Custom'

## Context & Practical Impact

Developers comparing Vercel plans now need to price two optional capabilities: Priority Projects at $200 per project per month and Page Integrity at $2 per 1,000 views. The firewall ceiling rises from 100 rules, 100 IPs and 30 bypasses to 500/500/200 somewhere in the table, but the diff does not expose column headers. Three bot-protection rows carry '-' cells, so treat them as excluded or unconfirmed rather than included. Confirm plan mapping before budgeting; tier attribution matters more than the headline numbers.

## Sources & Verification

- **Official URL:** https://vercel.com/pricing
- **Earlier Snapshot (2026-11-26T04:13:05+00:00):** `SHA256 7959787626871a9a12119899e234fd865b6722a79bbdd4a43c40b8ba7566a080`
- **Later Snapshot (2026-12-04T01:33:27+00:00):** https://web.archive.org/web/20261204013342id_/https://vercel.com/pricing (CDX `HIR5E77UP7XDTL3OU3CHROEYFNL4YV7H`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=vercel-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/vercel-pricing-2026-12-04.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
