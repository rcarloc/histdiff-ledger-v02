# OpenAI Deprecations change (2026-12-14)

On 2026-12-14, OpenAI Deprecations changed wording from "Before switching production traffic, use the same tasks to compare quality, latency, and c" to "Before switching production traffic, use the same tasks to compare quality, latency, and c".

## Verified Spec Changes (2026-12-13 -> 2026-12-14)

- Removed (2026-12-13): Before switching production traffic, use the same tasks to compare quality, latency, and cost per successful task, including usage from retries and corrections. If the old model ha
- Added (2026-12-14): Before switching production traffic, use the same tasks to compare quality, latency, and cost per successful task, including usage from retries and corrections. If the old model ha
- Added (2026-12-14): Look for model IDs in your eval assertions, including nested ones. If you replace a grader, check how often the new grader agrees with human labels . Use the same grader and rubric
- Added (2026-12-14): If you have no saved results or only scores from a different grader, compare the replacement model against your application's targets.

## Sources & Verification

- **Official URL:** https://platform.openai.com/docs/deprecations
- **Earlier Snapshot (2026-12-13T05:00:12+00:00):** `SHA256 8a1c2c7725c39cbd876ccae13a01aab7e98bccf955a8b915fbe55e7bcf8e4b94`
- **Later Snapshot (2026-12-14T04:06:30+00:00):** https://web.archive.org/web/20260201152859id_/https://platform.openai.com/docs/deprecations (CDX `GWSYEKNJC5IU3L24NL7VKZLGECWOKI3C`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=openai-deprecations
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/openai-deprecations-2026-12-14.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
