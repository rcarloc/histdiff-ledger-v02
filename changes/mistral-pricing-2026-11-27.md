# Mistral pricing FAQ swaps Medium for Large 4, OCR 4.1

Between 2026-11-26 and 2026-11-27, Mistral's pricing FAQ at https://mistral.ai/pricing changed its model guidance: the recommendation for most tasks and coding moved from Mistral Medium to Mistral Large 4, and the document AI pick moved from OCR to OCR 4.1. Audio/speech (Voxtral) and cost-sensitive (Mistral Small) recommendations were unchanged, as were stated per-token rates.

## Verified Spec Changes (2026-11-26 -> 2026-11-27)

- Default recommendation for most tasks and coding: Mistral Medium -> Mistral Large 4
- Document AI recommendation: OCR -> OCR 4.1
- Cost-sensitive projects recommendation: Mistral Small -> Mistral Small (unchanged)
- Audio and speech intelligence recommendation: Voxtral -> Voxtral (unchanged)
- Pricing example unchanged: Mistral Large at $0.5/M input and $1.5/M output, batch 50% discount, cached input up to 90% savings

## Context & Practical Impact

The FAQ now points developers to newer model designations (Large 4, OCR 4.1) as defaults, while the illustrative rate line and discount mechanics on the same page stay as before. That creates a gap: readers are steered to Large 4 but shown legacy Large pricing, so per-model rate cards and OCR per-1,000-page charges must be verified separately. Buyers should confirm actual Large 4 token rates and OCR 4.1 page pricing before forecasting spend, since FAQ copy alone does not establish any price, quota or limit change.

## Sources & Verification

- **Official URL:** https://mistral.ai/pricing
- **Earlier Snapshot (2026-11-26T05:04:26+00:00):** `SHA256 7d1d601c659771d4ca6d51bb970fa9e59a3e56a8cf5f0daea86d656ff249f648`
- **Later Snapshot (2026-11-27T21:48:03+00:00):** `SHA256 192a27672e229c2308eb494ad8b396c058560a30b3431f19c28db8c2911de071`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=mistral-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/mistral-pricing-2026-11-27.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
