# Cloudflare R2 Pricing change (2026-12-30)

On 2026-12-30, Cloudflare R2 Pricing changed wording from "Storing 1 GB for 5 days, then 3 GB for the remaining 25 days will be charged as 1 GB * 5/3" to "Storing 1 GB for 5 days and 3 GB for the remaining 25 days uses approximately 2.67 GB-mont".

## Verified Spec Changes (2026-12-16 -> 2026-12-30)

- Removed (2026-12-16): Storing 1 GB for 5 days, then 3 GB for the remaining 25 days will be charged as 1 GB * 5/30 month + 3 GB * 25/30 month = 2.66 GB-month
- Removed (2026-12-16): If a user writes 1,000 objects in R2 Infrequent Access storage with an average size of 1 GB, stores them for 5 days, and then deletes them (delete operations are free), and during 
- Removed (2026-12-16): Data retrieval (processing) | (1,000 objects) * (1 GB per object) = 1,000 GB | NA | 1,000 GB | $10.00
- Added (2026-12-30): Storing 1 GB for 5 days and 3 GB for the remaining 25 days uses approximately 2.67 GB-month ( (1 GB × 5 + 3 GB × 25) / 30 ). Cloudflare rounds this up to 3 GB-month before applying
- Added (2026-12-30): If a user writes 1,000 objects in R2 Infrequent Access storage with an average size of 1 GB, stores them for 5 days, and then deletes them (delete operations are free), and during 
- Added (2026-12-30): Data retrieval (processing) | (1,000 objects) * (1,000 reads per object) * (1 GB per read) = 1,000,000 GB | NA | 1,000,000 GB | $10,000.00

## Sources & Verification

- **Official URL:** https://developers.cloudflare.com/r2/pricing/
- **Earlier Snapshot (2026-12-16T06:18:55+00:00):** `SHA256 94edba063527b146eee5fb25e4f03221cb5d7a32c827971dc6a469c29cfadd03`
- **Later Snapshot (2026-12-30T07:27:02+00:00):** `SHA256 d45e95d231ee48504b75a27a79b2ead8dbfb305d378795bae39d28bb4d645271`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=cloudflare-r2-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/cloudflare-r2-pricing-2026-12-30.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
