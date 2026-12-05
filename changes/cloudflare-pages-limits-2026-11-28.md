# Cloudflare Pages 2026: Functions subrequests exempt from Workers request quota

Between 2026-11-26 and 2026-11-28, Cloudflare's Pages Limits page (https://developers.cloudflare.com/pages/platform/limits/) changed its Functions wording: subrequests from a Function to KV or Durable Object bindings no longer count as additional Workers requests, while each bound service keeps its own quotas and pricing. The page also reframed limits as applying by plan type rather than the Free plan only, and added Enterprise build-limit guidance.

## Verified Spec Changes (2026-11-26 -> 2026-11-28)

- Functions subrequests: once counted toward Workers plan quota including KV/Durable Object binding calls -> now do not count as additional Workers requests, though bound services keep their own quotas and pricing
- Limits scope: 'limits observed by the Cloudflare Free plan' -> 'limits apply to Cloudflare Pages by plan type'
- Builds timeout note: added sentence 'For Enterprise build limits, contact your account team.'
- Workers usage model: 'Standard usage model' -> 'Workers Standard usage model'
- Headers char limit: 'An individual header' max 2,000 characters -> 'Each header line' max 2,000 characters

## Context & Practical Impact

Developers estimating Workers request budgets for Pages Functions should recalculate: KV and Durable Object subrequests no longer consume additional Workers request quota, though those services bill separately, so total cost now depends on binding usage. The plan-type reframing signals the table covers Pro, Business, and Enterprise rather than Free only, and the new Enterprise build-limit pointer removes ambiguity for larger accounts. Numeric Free/Pro/Business build and domain limits in the visible diff are unchanged, so most small projects see no quota shift.

## Sources & Verification

- **Official URL:** https://developers.cloudflare.com/pages/platform/limits/
- **Earlier Snapshot (2026-11-26T04:13:05+00:00):** `SHA256 9e23f9b159609db8e952d7b9b17c2285e387c7635ae76e2489e6b6a5f064c9a0`
- **Later Snapshot (2026-11-28T08:31:12+00:00):** https://web.archive.org/web/20261128083120id_/https://developers.cloudflare.com/pages/platform/limits/ (CDX `MX2ZV6DMJB3LYVTX3TY6L2E74CIOK23B`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=cloudflare-pages-limits
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/cloudflare-pages-limits-2026-11-28.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
