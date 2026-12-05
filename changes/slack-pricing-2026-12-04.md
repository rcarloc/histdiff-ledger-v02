# Slack Enterprise+ drops $45 list price, adds CRM 2026

Between 2026-11-28 and 2026-12-04, Slack's pricing page at https://slack.com/pricing removed the published Enterprise+ rate of $45 USD per user/month when paying annually, replacing it with "Contact sales for pricing." The same update introduces Slack CRM, described as free with Business+ and built on Salesforce, while recasting prior CRM capabilities as Slack CRM features available upon request.

## Verified Spec Changes (2026-11-28 -> 2026-12-04)

- Enterprise+ pricing: "$45 USD per user / month, when paying annually" -> "Contact sales for pricing"
- Business+ inclusions: no listed Slack CRM -> "Includes Slack CRM"; add-on described as "Slack CRM Free" and "Free with Business+" built on Salesforce
- Feature naming: "CRM capabilities New" -> "Slack CRM New"
- CRM feature set: "Track leads & deals," "Manage support emails," "Prepare for meetings" -> "Sales Tracker," "Pre-built Slackbot Skills," "Deal channels," "Meeting insights," "Access Salesforce in Slack," each marked "Upon Request"

## Context & Practical Impact

The removal of Enterprise+'s published $45 rate makes budget forecasting harder and shifts evaluation to a sales conversation, which can slow procurement and obscure true per-seat costs. Conversely, bundling Slack CRM into Business+ at no extra charge may reduce spend for teams already standardizing on Salesforce, though several CRM features are marked "Upon Request," so availability and entitlements need confirmation. Buyers should verify contract terms, while developers should confirm which CRM data and Slackbot capabilities are exposed to their workspace before building integrations.

## Sources & Verification

- **Official URL:** https://slack.com/pricing
- **Earlier Snapshot (2026-11-28T08:31:12+00:00):** https://web.archive.org/web/20261128083129id_/https://slack.com/pricing (CDX `S6AWA7EXSC35LZGRSIO2C7O2EAANVNXQ`)
- **Later Snapshot (2026-12-04T01:33:27+00:00):** `SHA256 08004aacd54ee6ecfbe3b7283c3ba501288b2350b481e3c50afae10f0c8e8b4a`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=slack-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/slack-pricing-2026-12-04.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
