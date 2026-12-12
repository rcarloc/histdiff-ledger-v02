# OpenAI Deprecations change (2026-12-12)

On 2026-12-12, OpenAI Deprecations added: "Save the job and file IDs together so you know which files each job used or produced.".

## Verified Spec Changes (2026-12-11 -> 2026-12-12)

- Added (2026-12-12): Save the job and file IDs together so you know which files each job used or produced.
- Added (2026-12-12): List your jobs . While has_more is true , pass the last job's id as after to get the next page. If you only need one job and know its ID, retrieve that job instead.
- Added (2026-12-12): Save one record per job with id , model (the base model), fine_tuned_model , training_file , validation_file , and the full result_files array. The fine_tuned_model and validation_

## Sources & Verification

- **Official URL:** https://platform.openai.com/docs/deprecations
- **Earlier Snapshot (2026-12-11T15:55:01+00:00):** `SHA256 7c11c4bbe816c33e4ff146fe73136da39cd88867ee16982b28c74c750a3e05ad`
- **Later Snapshot (2026-12-12T06:19:38+00:00):** `SHA256 cace7abf9eca09cf9303d2c7bf89be8520c9916f7cb7fb73495563b0a5a1492c`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=openai-deprecations
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/openai-deprecations-2026-12-12.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
