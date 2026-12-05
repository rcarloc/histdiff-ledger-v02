# Anthropic Retires Sonnet 4.5, Drops Opus 4.8 Fast Mode 2026

Anthropic's November 30, 2026 release notes add several API changes since November 26: Claude Sonnet 4.5 (claude-sonnet-4-5-20250929 and claude-sonnet-4-5) is retired on the Claude API, so all requests now return errors, and fast mode is removed for Claude Opus 4.8, though the model stays available. A beta projects analytics endpoint and expanded Compliance API coverage also ship at https://docs.anthropic.com/en/release-notes/overview.

## Verified Spec Changes (2026-11-26 -> 2026-12-01)

- Claude Sonnet 4.5 (claude-sonnet-4-5-20250929, claude-sonnet-4-5) on the Claude API: requests previously served -> now return errors; recommended upgrade is Claude Sonnet 5.5.
- Claude Opus 4.8 fast mode: speed "fast" previously accepted -> now errors, while Claude Opus 4.8 remains available when speed is omitted; fast mode continues on Claude Opus 5.5.
- Enterprise Analytics API: classic-project usage only -> adds beta daily usage for the new projects experience at GET /v1/organizations/analytics/projects.
- Compliance API: classic projects only -> now returns new-experience projects with is_coordinated set to true and chan_ IDs, plus a project_ids[] remote-session filter.
- Claude Managed Agents: agents setting speed "fast" on Opus 4.8 -> must resend the model object without speed to keep the model, creating a new agent version.

## Context & Practical Impact

Developers pinned to Claude Sonnet 4.5 face hard failures and must migrate to Sonnet 5.5, while Opus 4.8 users lose fast mode unless they move to Opus 5.5; dropping the speed field keeps Opus 4.8 working. Enterprise beta customers gain per-project analytics and Compliance API coverage, but must handle chan_-prefixed IDs, the project_ids[] filter, and new Managed Agents versions after edits. The trade-off is short-term migration and version churn against continued access to existing models and richer project-level reporting.

## Sources & Verification

- **Official URL:** https://docs.anthropic.com/en/release-notes/overview
- **Earlier Snapshot (2026-11-26T05:04:26+00:00):** `SHA256 caec0c9e92d03aa4ed4aa5c11ace6b6686e5e34a94940df77933268d188e8b08`
- **Later Snapshot (2026-12-01T03:31:08+00:00):** `SHA256 6ac938922c6ebd04d3f1572ff096a5aac751fc70673b37f553888b533871dde9`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=anthropic-release-notes
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/anthropic-release-notes-2026-12-01.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
