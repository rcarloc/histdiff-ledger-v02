# Anthropic Release Notes change (2026-12-21)

On 2026-12-21, Anthropic Release Notes changed wording from "If your fast mode requests can fall back to Claude Opus 4.8, check that model's fallback e" to "If your fast mode requests can fall back to Claude Opus 4.8, check that model's fallback e".

## Verified Spec Changes (2026-12-19 -> 2026-12-21)

- Removed (2026-12-19): If your fast mode requests can fall back to Claude Opus 4.8, check that model's fallback entry. Fallback for fast mode requests says what to set for speed with server-side fallback
- Removed (2026-12-19): We're resuming billing for refusals that arrive before any output when stop_details.category is "bio" , "frontier_llm" , or "reasoning_extraction" , the categories where we measure
- Removed (2026-12-19): thinking.display accepts a third value, "updates" , in beta ( thinking-display-updates-2026-08-18 header). Reasoning comes back with an empty thinking field, as under "omitted" , a
- Added (2026-12-21): If your fast mode requests can fall back to Claude Opus 4.8, check that model's fallback entry. Fallback with fast mode says what to set for speed with server-side fallback and wit
- Added (2026-12-21): We're resuming billing for refusals that arrive before any output when stop_details.category is "bio" , "frontier_llm" , or "reasoning_extraction" , the categories where we measure
- Added (2026-12-21): thinking.display accepts a third value, "updates" , in beta ( thinking-display-updates-2026-08-18 header). Reasoning comes back with an empty thinking field, as under "omitted" , a

## Sources & Verification

- **Official URL:** https://docs.anthropic.com/en/release-notes/overview
- **Earlier Snapshot (2026-12-19T05:47:44+00:00):** `SHA256 f3128cce1aef004c45a60eac715eae393f6c826da222994d6df8d5671a24dd66`
- **Later Snapshot (2026-12-21T06:33:15+00:00):** `SHA256 24b11bbbd881144996d2d96f4faff4fbe0bf760e7e72c1a81681de3414d72ceb`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=anthropic-release-notes
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/anthropic-release-notes-2026-12-21.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
