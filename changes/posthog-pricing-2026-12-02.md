# PostHog pricing copy adds feature flags to billed items, 2026

On 2026-12-02, PostHog's pricing page at https://posthog.com/pricing changed the billing note from 'when you pay for an event or a session recording' to 'when you pay for an event, a session recording, or a feature flag.' No rates, quotas, or plan limits changed; the edit adds feature flags to the enumerated pay-per-use items on the page.

## Verified Spec Changes (2026-12-01 -> 2026-12-02)

- Billing note scope: 'an event or a session recording' -> 'an event, a session recording, or a feature flag'
- Feature flags added as a hyperlinked pay-per-use item alongside events and session recordings
- No numeric rate, free-tier quota, plan limit, or API term changed in this diff

## Context & Practical Impact

The edit only rewords explanatory copy beneath PostHog's pricing table, but it tells developers that feature flags now sit alongside events and session recordings in the metered billing narrative. Buyers comparing self-hosted versus cloud costs should confirm feature flag request volumes against the pricing table rather than assuming flags are free; conversely, no new numeric rate, free-tier quota, or API limit is published in this diff, so budgets based on this page alone remain unchanged.

## Sources & Verification

- **Official URL:** https://posthog.com/pricing
- **Earlier Snapshot (2026-12-01T16:46:26+00:00):** `SHA256 81aa20b98edfc50cf6d73ca1f3e9c792693438e3821275a068099fe7608ea196`
- **Later Snapshot (2026-12-02T22:10:58+00:00):** https://web.archive.org/web/20261201164655id_/https://posthog.com/pricing (CDX `WNV5QFOTTNHFT4P24SPB5GWHAOUQCV6B`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=posthog-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/posthog-pricing-2026-12-02.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
