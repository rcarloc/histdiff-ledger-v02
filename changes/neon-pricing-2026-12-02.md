# Neon cuts public network transfer overage to $0.09/GB in 2026

Neon lowered its Launch and Scale public network transfer overage rate from $0.10 per GB to $0.09 per GB, a 10% reduction, between the 2026-11-26 and 2026-12-02 snapshots of https://neon.tech/pricing. The 500 GB per project monthly included allowance is unchanged, as is the Free plan's 5 GB per project per month. The page's last-updated date moved from November 4, 2026 to December 1, 2026.

## Verified Spec Changes (2026-11-26 -> 2026-12-02)

- Launch and Scale public network transfer overage: $0.10/GB -> $0.09/GB, a 10% reduction
- Two additional plan-comparison rows also changed from $0.10/GB to $0.09/GB while retaining the 500 GB per project included allowance
- Page last-updated line: November 4, 2026 -> December 1, 2026
- Unchanged: Free plan 5 GB per project per month across up to 100 projects, and the separate $0.01 per GB line

## Context & Practical Impact

For teams running data-heavy workloads, public network transfer is a metered cost that applies only after the 500 GB per project monthly allowance, shared by Postgres, Object Storage and Functions. A $0.01 per GB cut lowers overage spend by roughly 10%, meaningful for high-egress projects but negligible for typical small deployments. Buyers comparing providers should note the allowance and Free plan caps did not change, so budget impact scales with egress volume rather than with plan tier.

## Sources & Verification

- **Official URL:** https://neon.tech/pricing
- **Earlier Snapshot (2026-11-26T04:13:05+00:00):** `SHA256 a2f957903fbee1e7ce36804cc736141f07ad03acda913ef607e96af81497a718`
- **Later Snapshot (2026-12-02T22:10:58+00:00):** https://web.archive.org/web/20250518053555id_/https://neon.tech/pricing (CDX `KPOBMH2NTCBVECYLHW2PIHI6RBJ6VTNX`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=neon-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/neon-pricing-2026-12-02.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
