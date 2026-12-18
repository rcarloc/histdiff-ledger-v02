# Stripe API Upgrades change (2026-12-18)

On 2026-12-18, Stripe API Upgrades changed wording from "client = Stripe : : StripeClient . new ( 'sk_test_...' , stripe_version : '2026-11-18.endi" to "United States".

## Verified Spec Changes (2026-12-11 -> 2026-12-18)

- Removed (2026-12-11): client = Stripe : : StripeClient . new ( 'sk_test_...' , stripe_version : '2026-11-18.endive' )
- Removed (2026-12-11): intent = client . v1 . payment_intents . retrieve ( '{{PAYMENT_INTENT_ID}}' , { } , { stripe_version : '2026-11-18.endive' } , )
- Removed (2026-12-11): In the Stripe Dashboard or API, create a new event destination configured for thin events.
- Added (2026-12-18): United States
- Added (2026-12-18): client = Stripe : : StripeClient . new ( 'sk_test_...' , stripe_version : '2026-12-16.endive' )
- Added (2026-12-18): intent = client . v1 . payment_intents . retrieve ( '{{PAYMENT_INTENT_ID}}' , { } , { stripe_version : '2026-12-16.endive' } , )

## Sources & Verification

- **Official URL:** https://docs.stripe.com/upgrades
- **Earlier Snapshot (2026-12-11T15:55:01+00:00):** `SHA256 4c05630ec12169a026f311a02617cc2463a19c8867881d5c00bcfea525cc4626`
- **Later Snapshot (2026-12-18T05:58:57+00:00):** `SHA256 0b72aa3a42b654e2521a697d232459dd0b2b785fa81b34b4f5978345e5b38d8f`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=stripe-upgrades
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/stripe-upgrades-2026-12-18.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
