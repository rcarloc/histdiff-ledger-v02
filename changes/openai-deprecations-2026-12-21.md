# OpenAI Deprecations change (2026-12-21)

On 2026-12-21, OpenAI Deprecations added: "The listed text-to-speech replacement can't run on /v1/audio/speech . If you choose this replacement, use the Realt".

## Verified Spec Changes (2026-12-17 -> 2026-12-21)

- Added (2026-12-21): The listed text-to-speech replacement can't run on /v1/audio/speech . If you choose this replacement, use the Realtime API . Check the voice, audio format, and data retention requi
- Added (2026-12-21): A model_not_found error alone doesn't confirm retirement. Check model availability . If the API confirms that the model has retired, stop retrying that ID.
- Added (2026-12-21): For jobs that send requests in parallel, test the replacement before resuming the queue.

## Sources & Verification

- **Official URL:** https://platform.openai.com/docs/deprecations
- **Earlier Snapshot (2026-12-17T06:44:02+00:00):** `SHA256 60ebb3c89901569a27085c9b85acf51fd8e50576079d6c04c2b047ed44cfe193`
- **Later Snapshot (2026-12-21T06:33:15+00:00):** `SHA256 0b39e5c73e2bc2ef38b8483678cbb022b9ca0d36bf8fe375d57326d68d4a51fc`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=openai-deprecations
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/openai-deprecations-2026-12-21.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
