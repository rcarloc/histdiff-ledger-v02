# Anthropic Release Notes change (2026-12-16)

On 2026-12-16, Anthropic Release Notes added: "December 16, 2026".

## Verified Spec Changes (2026-12-15 -> 2026-12-16)

- Added (2026-12-16): December 16, 2026
- Added (2026-12-16): API tracing now covers the advisor tool 's calls to its model. Each call has an anthropic.model_request span with the advisor's model and token usage.
- Added (2026-12-16): API tracing now covers compactions in Managed Agents sessions. A compaction's model and token usage are now on the spans for its model requests, so update any queries that read the

## Sources & Verification

- **Official URL:** https://docs.anthropic.com/en/release-notes/overview
- **Earlier Snapshot (2026-12-15T19:53:24+00:00):** `SHA256 19003d2ae6926bd5e7ed9023b15999e04b9642f098e86dd22e518df5d7a5939e`
- **Later Snapshot (2026-12-16T06:18:55+00:00):** `SHA256 fb2693116bd8d9fcb473f27a8b82e3ed561a052115b91d79180e01895163589a`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=anthropic-release-notes
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/anthropic-release-notes-2026-12-16.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
