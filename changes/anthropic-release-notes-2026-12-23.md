# Anthropic Release Notes change (2026-12-23)

On 2026-12-23, Anthropic Release Notes changed wording from "On models later than Claude 5.5, a response with structured outputs or strict tool calls c" to "Claude Enterprise cost and usage reports can now have null in model , product , and contex".

## Verified Spec Changes (2026-12-22 -> 2026-12-23)

- Removed (2026-12-22): On models later than Claude 5.5, a response with structured outputs or strict tool calls can stop with the new stop reason schema_enforcement_failed . It means that the output neve
- Added (2026-12-23): Claude Enterprise cost and usage reports can now have null in model , product , and context_window . This applies to data from November 1, 2026 (UTC), in the Usage and Cost Analyti
- Added (2026-12-23): These reports now show some costs during the month instead of after it closes. They aren't new charges. November and December 2026 totals can be higher than in reports that you sav
- Added (2026-12-23): In rare cases on models later than Claude 5.5, a response with structured outputs or strict tool calls can stop with the new stop reason schema_enforcement_failed . It means that t

## Sources & Verification

- **Official URL:** https://docs.anthropic.com/en/release-notes/overview
- **Earlier Snapshot (2026-12-22T19:47:31+00:00):** `SHA256 53ed614d0d3098ef53d4b17e20cdd396ec024b92ab1f51eac38b4aa7a370cba3`
- **Later Snapshot (2026-12-23T06:41:13+00:00):** `SHA256 6706d2e57ca3be987c6cfcfd08e8d176dfd806cd58c4cccd846b9253f0283461`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=anthropic-release-notes
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/anthropic-release-notes-2026-12-23.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
