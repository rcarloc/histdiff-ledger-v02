# OpenAI adds gpt-realtime-2, gpt-live-1 June 2027 shutdowns

OpenAI's deprecations page added two entries between 2026-12-01 and 2026-12-02: gpt-realtime-2 and gpt-live-1 now show Deprecated status, Jun 1, 2027 shutdown dates, and replacement models gpt-realtime-2.1 and gpt-live-1.1, with a Dec 1, 2026 notice date for both. A speech-migration line also gained a GPT-Live guide link. URL: https://platform.openai.com/docs/deprecations.

## Verified Spec Changes (2026-12-01 -> 2026-12-02)

- gpt-realtime-2: not listed in the table -> listed as Deprecated, shutdown Jun 1, 2027, replacement gpt-realtime-2.1, notice date Dec 1, 2026
- gpt-live-1: not listed in the table -> listed as Deprecated, shutdown Jun 1, 2027, replacement gpt-live-1.1, notice date Dec 1, 2026
- Speech migration sentence: 'Realtime API guide and the transcription guide' -> 'Realtime API guide, the GPT-Live guide, and the transcription guide'
- Each new row pairs a Dec 1, 2026 notice date with a Jun 1, 2027 shutdown date, a six-month notice-to-shutdown window

## Context & Practical Impact

Developers using gpt-realtime-2 or gpt-live-1 now have a Dec 1, 2026 notice date and a Jun 1, 2027 shutdown, with named successors gpt-realtime-2.1 and gpt-live-1.1 plus a new GPT-Live guide link for speech migrations. That leaves roughly six months between notice and shutdown. The diff hunk covers only scheduling and documentation; pricing, quota, and rate-limit details are not present in it and need separate verification before planning a migration.

## Sources & Verification

- **Official URL:** https://platform.openai.com/docs/deprecations
- **Earlier Snapshot (2026-12-01T16:46:26+00:00):** `SHA256 ea7bcd0df0ee753b85685b7dd5b1f59d12963b3e05be02cb261f71a1bf997dc3`
- **Later Snapshot (2026-12-02T11:32:42+00:00):** `SHA256 7f1784c06aa5c02a0156023c71f4392e12605618b66a940538978472856edc8f`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=openai-deprecations
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/openai-deprecations-2026-12-02.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
