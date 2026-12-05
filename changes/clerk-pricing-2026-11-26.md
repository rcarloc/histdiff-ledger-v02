# Clerk Pricing 2026: Custom Roles Capped at 10, Per-Seat Billing Included

Clerk's pricing page changed in its 2026-11-26 Wayback capture at https://clerk.com/pricing. Custom roles dropped from unlimited to a cap of 10 per instance, with more available only via support contact. Subscription billing now includes per-seat plans, while usage-based billing remains listed as coming soon. Pricing percentages, including the 0.7% Clerk Billing fee, were unchanged.

## Verified Spec Changes (2026-11-26 -> 2026-11-26)

- Custom roles quota: unlimited -> up to 10 per instance, with additional roles requiring support contact
- Per-seat billing status: coming soon -> included in subscription billing feature set
- Usage-based billing status unchanged: still listed as coming soon
- Billing fee structure unchanged: Stripe 2.9% + $0.30 plus Clerk Billing 0.7%

## Context & Practical Impact

Teams building fine-grained access control should audit custom role usage, since hierarchies requiring more than 10 roles per instance now need a support arrangement rather than self-service. Conversely, per-seat subscription billing moving from announced to included removes a blocker for seat-based SaaS launches and reduces custom payment integration work. The unchanged 0.7% Billing fee keeps unit economics stable, so the practical cost shift is administrative overhead on role provisioning rather than pricing.

## Sources & Verification

- **Official URL:** https://clerk.com/pricing
- **Earlier Snapshot (2026-11-26T05:04:26+00:00):** `SHA256 35b1d894ad5f518281b306f4f4396b1bea8bfa48bfd2a0e3e06daf2318d8f99a`
- **Later Snapshot (2026-11-26T22:05:44+00:00):** https://web.archive.org/web/20261114142359id_/https://clerk.com/pricing (CDX `XD4C6DH6UWRW3RYOE6SZWSAY3MHUD22F`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=clerk-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/clerk-pricing-2026-11-26.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
