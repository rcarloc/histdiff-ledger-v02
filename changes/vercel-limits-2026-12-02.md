# Vercel adds documented rate limit response headers in 2026

Between 2026-12-01 and 2026-12-02, the Vercel Limits page at https://vercel.com/docs/limits added a "Rate limit headers" section and a matching table-of-contents entry that did not exist before. The docs now specify four response headers: X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Reset, and Retry-After, the last sent only on HTTP 429 responses. No numeric limits or quotas were changed.

## Verified Spec Changes (2026-12-01 -> 2026-12-02)

- Undocumented response headers -> X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Reset and Retry-After now documented as part of the REST API rate limit contract
- No 429 retry guidance -> Retry-After documented as seconds to wait, emitted only on HTTP 429 responses
- Single header table -> additional note that dynamic quotas reuse the same header names, with limit/remaining as whole numbers in the quota's unit
- Table of contents without headers -> new "Rate limit headers" entry inserted between "Rate limits" and "Rate limit examples"

## Context & Practical Impact

Developers calling the Vercel REST API can now build backoff and budget logic against a documented contract instead of guessed header names. The change clarifies that the three X-RateLimit headers appear on normal responses, while Retry-After is 429-only, so clients must check presence before reading. The dynamic-quota note matters for teams on usage-based allowances, where limit and remaining are whole numbers in the quota's own unit rather than request counts. No advertised limits moved, so existing integrations should behave identically.

## Sources & Verification

- **Official URL:** https://vercel.com/docs/limits
- **Earlier Snapshot (2026-12-01T16:46:26+00:00):** https://web.archive.org/web/20261201164633id_/https://vercel.com/docs/limits (CDX `5XT2ER5GIM35DASXFF35NX6YURO5B2V4`)
- **Later Snapshot (2026-12-02T11:32:42+00:00):** https://web.archive.org/web/20261201164633id_/https://vercel.com/docs/limits (CDX `5XT2ER5GIM35DASXFF35NX6YURO5B2V4`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=vercel-limits
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/vercel-limits-2026-12-02.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
