# Notion Business/Enterprise seats add Standard and Select AI credit quotas, 2026

Between 2026-12-01 and 2026-12-02, Notion's pricing FAQ at https://www.notion.com/pricing went from no AI credit explanation to defining two monthly credit pools for each Business and Enterprise seat: Standard credits for Auto-selected models and Select credits for user-chosen models and owned Custom Agents. Admins can now buy additional workspace credits for shared agents, Workers, and high-consumption models; no numeric allowances were published.

## Verified Spec Changes (2026-12-01 -> 2026-12-02)

- Before: no AI credit FAQ entry existed -> After: a "How do AI credits work?" entry was added to the pricing page.
- Before: no per-seat AI credit split was documented -> After: every Business and Enterprise seat includes monthly Standard credits (Auto model selection) and Select credits (user-chosen models and owned Custom Agents).
- Before: no purchasable credit path was described -> After: admins can buy workspace Notion credits usable for shared Custom Agents, Workers, and high credit consumption models.
- Before: no overflow handling was stated -> After: purchased credits explicitly cover usage beyond the included per-seat allowances.

## Context & Practical Impact

For teams on Business or Enterprise, AI usage is now metered through two named pools per seat, which changes capacity planning: Auto-selected features draw on Standard credits while model choice and owned Custom Agents consume Select credits. Buyers should expect overage purchasing rather than unlimited AI, and high-consumption models or shared Workers can drain workspace-purchased credits. Developers building Custom Agents should track which pool each call hits, since mixing model selection and automation may split spend across quotas that are not numerically documented on the page.

## Sources & Verification

- **Official URL:** https://www.notion.com/pricing
- **Earlier Snapshot (2026-12-01T16:46:26+00:00):** https://web.archive.org/web/20261201164643id_/https://www.notion.com/pricing (CDX `SJLT74JVPMYLHEFAHNTXTT7JSBTONHD5`)
- **Later Snapshot (2026-12-02T11:32:42+00:00):** `SHA256 ea69735e45b7ba7e1d18038c696277a04e3e8a375deb1c88029c37aaa45fe2c8`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=notion-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/notion-pricing-2026-12-02.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
