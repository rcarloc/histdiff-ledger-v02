# Fly.io SSL certificates now billed full month, no proration

Fly.io's pricing page changed between November 27 and December 2, 2026, adding a non-proration rule for SSL certificates at https://fly.io/docs/about/pricing/. Previously the page listed $0.10/month per single-hostname certificate and $1/month per wildcard, with the first 10 single-hostname certificates free per organization but said nothing about partial months. It now states certificates are charged the full monthly price if they exist at any point in the month, including brief last-day creation or first-day deletion.

## Verified Spec Changes (2026-11-27 -> 2026-12-02)

- SSL certificate billing: no partial-month guidance -> full monthly charge whenever a certificate exists at any point in a month.
- Single-hostname certificates: $0.10/month with first 10 free per organization -> unchanged price and allowance, but now explicitly not prorated.
- Wildcard certificates: $1/month -> unchanged price, but now explicitly not prorated.
- Adding on the last day or deleting a certificate or its app on the first: previously unspecified -> full monthly charge still applies.

## Context & Practical Impact

For developers and buyers, this is a billing-policy clarification rather than a price increase: the listed certificate rates remain unchanged. The practical risk is timing. Creating a certificate near month-end, or deleting one immediately, can still incur the full monthly fee, so automation that briefly provisions certificates may generate charges. Teams should review certificate lifecycles and avoid unnecessary short-lived certificates, especially wildcard certificates at $1/month. Fly.io's first-10 free allowance still applies per organization for single-hostname certificates.

## Sources & Verification

- **Official URL:** https://fly.io/docs/about/pricing/
- **Earlier Snapshot (2026-11-27T21:48:03+00:00):** `SHA256 28b8433218a084492d056c691dbf49df98169f84a720ed15663466344cdcb753`
- **Later Snapshot (2026-12-02T22:10:58+00:00):** https://web.archive.org/web/20260917184311id_/https://fly.io/docs/about/pricing/ (CDX `CSWQXVNPSDLOU7JCZKGCLSYJOF7G2ZB3`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=fly-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/fly-pricing-2026-12-02.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
