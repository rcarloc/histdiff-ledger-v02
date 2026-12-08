# Cloudflare R2 Pricing change (2026-12-08)

On 2026-12-08, Cloudflare R2 Pricing changed wording from "For the Infrequent Access storage class, data retrieval fees apply. There are no charges f" to "For the Infrequent Access storage class, data retrieval fees apply. There are no charges f".

## Verified Spec Changes (2026-11-26 -> 2026-12-08)

- Removed (2026-11-26): For the Infrequent Access storage class, data retrieval fees apply. There are no charges for egress bandwidth for any storage class.
- Removed (2026-11-26): Storage | $0.015 / GB-month | $0.01 / GB-month
- Removed (2026-11-26): Storage | (1,000 objects) * (1 GB per object) = 1,000 GB-months | 10 GB-months | 990 GB-months | $14.85
- Added (2026-12-08): For the Infrequent Access storage class, data retrieval fees apply. There are no charges for egress for any storage class.
- Added (2026-12-08): Standard storage pricing change
- Added (2026-12-08): R2 Standard storage pricing is changing from $0.015 / GB-month to $0.0185 / GB-month:

## Sources & Verification

- **Official URL:** https://developers.cloudflare.com/r2/pricing/
- **Earlier Snapshot (2026-11-26T05:04:26+00:00):** `SHA256 412bab67a463c403d4c44793811a665d1b59409752cb6989bc00a22f4ccbfa91`
- **Later Snapshot (2026-12-08T23:53:16+00:00):** `SHA256 8e649eafb8da60d39dcf8f855ce0a639008e960deceff5693236a2b04b795ec6`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=cloudflare-r2-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/cloudflare-r2-pricing-2026-12-08.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
