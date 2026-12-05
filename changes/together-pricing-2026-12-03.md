# Together AI adds Step 5 pricing at $1.00, $0.10 cached, $2.70 in 2026

Between 2026-12-02 and 2026-12-03, Together AI's pricing page (https://www.together.ai/pricing) added a Step 5 model entry in two table locations, with no prior Step 5 row. The first insertion contributes five lines (Step 5, $1.00, $0.10, cached, $2.70); the second contributes four (Step 5, $1.00, $0.10 cached, $2.70), differing only in line wrapping. Existing GLM-5.3-Flash at $0.15 is unchanged.

## Verified Spec Changes (2026-12-02 -> 2026-12-03)

- Step 5 row: absent -> present in both table locations, placed after the $2.50 line and before GLM-5.3-Flash.
- First hunk (~line 83): +5 lines — Step 5, $1.00, $0.10, (cached), $2.70 as separate lines.
- Second hunk (~line 191): +4 lines — Step 5, $1.00, $0.10 (cached), $2.70, with the cached price on one line.
- GLM-5.3-Flash ($0.15) and preceding $2.50 / $0.042 (cached) values remain unchanged context.
- No deletions in either hunk: the edit is pure insertion, with no existing price removed or altered.

## Context & Practical Impact

The change matters primarily to developers comparing per-token costs before integrating a model, since Step 5 now appears with $1.00, $0.10 (cached) and $2.70 figures where no row existed previously. Because the two insertions cover the same four values and differ only in how the cached price is wrapped, the underlying pricing is consistent across both table positions. Buyers should note the added row sits between the $2.50 rows and GLM-5.3-Flash at $0.15, so Step 5 prices above the cheapest flash-tier option shown.

## Sources & Verification

- **Official URL:** https://www.together.ai/pricing
- **Earlier Snapshot (2026-12-02T22:10:58+00:00):** https://web.archive.org/web/20261130065015id_/https://www.together.ai/pricing (CDX `XJBF23HHXOUES47P4LRKGETU3NJ6LJNB`)
- **Later Snapshot (2026-12-03T15:35:01+00:00):** `SHA256 ff26fb20c4060166839286123c6a3255940103b22809366271a320902bedd690`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=together-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/together-pricing-2026-12-03.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
