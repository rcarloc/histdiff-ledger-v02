# Stripe API Upgrades change (2026-12-08)

On 2026-12-08, Stripe API Upgrades changed wording from "const express = require ( 'express' ) ; const client = require ( 'stripe' ) ( process . en" to "ThinWebhookHandler.java".

## Verified Spec Changes (2026-12-05 -> 2026-12-08)

- Removed (2026-12-05): const express = require ( 'express' ) ; const client = require ( 'stripe' ) ( process . env . STRIPE_SECRET_KEY , {
- Removed (2026-12-05): apiVersion : '2026-09-30.endive' , } ) ; const app = express ( ) ; // New thin event endpoint
- Removed (2026-12-05): app . post ( '/webhook/thin' ,
- Added (2026-12-08): ThinWebhookHandler.java
- Added (2026-12-08): Select a language
- Added (2026-12-08): import com . stripe . StripeClient ; import com . stripe . events . V 1 CustomerCreatedEvent ; import com . stripe . events . V 1 CustomerCreatedEventNotification ; import com . st

## Sources & Verification

- **Official URL:** https://docs.stripe.com/upgrades
- **Earlier Snapshot (2026-12-05T08:33:58+00:00):** `SHA256 200a8e45fe26bc93732426d958e216a56c489f85c98e5bcf48f832006193cdd9`
- **Later Snapshot (2026-12-08T23:53:16+00:00):** `SHA256 c0926c20dc8095a928ca6c49686a42d4dd201c86253af9a94f5b2a4a0fa6e48e`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=stripe-upgrades
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/stripe-upgrades-2026-12-08.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
