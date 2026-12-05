# Anthropic Claude Enterprise file checks enter beta, December 2026

Anthropic's release notes overview added a December 4, 2026 entry introducing beta file checks for Inference hooks, available to Claude Enterprise organizations. Previously the page's newest entry was December 3, 2026; the delta is one new section, with no changes to that prior Terraform provider note. The new control lets an AI security server allow or deny some files members upload on claude.ai before storage. URL: https://docs.anthropic.com/en/release-notes/overview

## Verified Spec Changes (2026-12-04 -> 2026-12-04)

- Release notes overview: newest section dated December 3, 2026 -> new section dated December 4, 2026 added above it.
- File checks for Inference hooks: not listed -> in beta for Claude Enterprise organizations.
- claude.ai uploads: no stated pre-storage allow/deny step -> AI security server can allow or deny some files before they are stored.
- Scope wording: full coverage -> limited to some files that members upload on claude.ai.
- December 3, 2026 Terraform provider beta entry: unchanged -> unchanged in the diff.

## Context & Practical Impact

For enterprise buyers, the change adds a pre-storage security gate for claude.ai uploads, letting an organization's AI security server block selected files before they are persisted rather than only after ingestion. Because the note scopes coverage to some files, Enterprise organizations and their integrators should confirm which file types and paths are actually inspected, and plan for beta limitations and possible upload friction or false denials. The entry is release-note only: no pricing, quota, model, or API surface change is stated, and the underlying hooks interface is not documented here.

## Sources & Verification

- **Official URL:** https://docs.anthropic.com/en/release-notes/overview
- **Earlier Snapshot (2026-12-04T01:33:27+00:00):** `SHA256 3e535569ab99ad7bb202c35dba5d45ad978eefd5d3a38c4e03abacee68adf446`
- **Later Snapshot (2026-12-04T21:20:17+00:00):** `SHA256 c76abb219abd5235a543abe9475adfb1a86589cefd36224c010d885f7c5e5a14`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=anthropic-release-notes
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/anthropic-release-notes-2026-12-04-c76abb.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
