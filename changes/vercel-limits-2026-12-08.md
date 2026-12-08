# Vercel Limits change (2026-12-08)

On 2026-12-08, Vercel Limits changed wording from "Drive filesystem reads per minute for Hobby plan. Each read starts a drive cell. | api-dri" to "Drive filesystem reads per minute for Hobby plan that first have to get the drive or snaps".

## Verified Spec Changes (2026-12-05 -> 2026-12-08)

- Removed (2026-12-05): Drive filesystem reads per minute for Hobby plan. Each read starts a drive cell. | api-drives-fs-read-hobby | 10 | 60 | owner
- Removed (2026-12-05): Drive filesystem reads per minute for Pro plan. Each read starts a drive cell. | api-drives-fs-read-pro | 30 | 60 | owner
- Removed (2026-12-05): Drive filesystem reads per minute for Enterprise plan. Each read starts a drive cell. | api-drives-fs-read-enterprise | 60 | 60 | owner
- Added (2026-12-08): Drive filesystem reads per minute for Hobby plan that first have to get the drive or snapshot ready. | api-drives-fs-read-hobby | 10 | 60 | owner
- Added (2026-12-08): Drive filesystem reads per minute for Pro plan that first have to get the drive or snapshot ready. | api-drives-fs-read-pro | 30 | 60 | owner
- Added (2026-12-08): Drive filesystem reads per minute for Enterprise plan that first have to get the drive or snapshot ready. | api-drives-fs-read-enterprise | 60 | 60 | owner

## Sources & Verification

- **Official URL:** https://vercel.com/docs/limits
- **Earlier Snapshot (2026-12-05T08:33:58+00:00):** https://web.archive.org/web/20261205083406id_/https://vercel.com/docs/limits (CDX `L2WIRTF77J7GUY4OL74DWXVYGILOKI44`)
- **Later Snapshot (2026-12-08T11:24:55+00:00):** https://web.archive.org/web/20261208112502id_/https://vercel.com/docs/limits (CDX `DNXD6XJ5STOPZZRNVMCTXYA3GQTIDZS5`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=vercel-limits
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/vercel-limits-2026-12-08.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
