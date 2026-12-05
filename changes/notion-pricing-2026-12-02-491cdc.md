# Notion narrows 2026 Standard credit coverage for AI Meeting Notes, Autofill

On 2026-12-02, https://www.notion.com/pricing changed its Standard credits description from “Used for work where Notion picks the model, like Notion Agent on Auto, AI Meeting Notes, and Database Autofill.” to “Used for work where Notion picks the model, like Notion Agent on Auto.” The same edit appears in both the Workers Beta and Notion AI sections, removing AI Meeting Notes and Database Autofill from the stated examples. No credit quantity or price changed.

## Verified Spec Changes (2026-12-02 -> 2026-12-02)

- Workers Beta Standard credits: covered work where Notion picks the model, citing Notion Agent on Auto, AI Meeting Notes, and Database Autofill -> same clause now cites only Notion Agent on Auto.
- Notion AI Standard credits: covered work where Notion picks the model, citing Notion Agent on Auto, AI Meeting Notes, and Database Autofill -> same clause now cites only Notion Agent on Auto.
- Named feature examples for Standard credits: three examples -> one example, with AI Meeting Notes and Database Autofill removed.

## Context & Practical Impact

The edit leaves listed seat prices, credit volumes, and plan limits intact, but narrows the published description of what Standard credits cover when Notion selects the model. Developers and buyers budgeting for AI Meeting Notes or Database Autofill should verify whether those features still draw on Standard credits, now use another credit pool, or require add-on spend; the diff removes them from the examples without stating a replacement billing rule. Until Notion clarifies, treat the prior inclusion as unconfirmed.

## Sources & Verification

- **Official URL:** https://www.notion.com/pricing
- **Earlier Snapshot (2026-12-02T11:32:42+00:00):** `SHA256 ea69735e45b7ba7e1d18038c696277a04e3e8a375deb1c88029c37aaa45fe2c8`
- **Later Snapshot (2026-12-02T22:10:58+00:00):** https://web.archive.org/web/20261202175932id_/https://www.notion.com/pricing (CDX `W2GPFKBACL7JLN7P6UPK4INGVLIICZTX`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=notion-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/notion-pricing-2026-12-02-491cdc.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
