# GitHub Copilot removes Claude Opus 4.8 fast mode preview 2026

Between the 2026-11-26 and 2026-12-02 snapshots of GitHub Copilot Plans (https://docs.github.com/en/copilot/get-started/plans-for-github-copilot), the model list dropped one entry: "Claude Opus 4.8 (fast mode) (preview)" went from present to absent. Net change is one removed model line, appearing twice (two tables). No pricing, quota, or policy edits shipped in this diff.

## Verified Spec Changes (2026-11-26 -> 2026-12-02)

- Model list: "Claude Opus 4.8 (fast mode) (preview)" present -> removed
- Removal appears in both model tables (2 identical deletions)
- Adjacent entries unchanged: Claude Haiku 5.5, Claude Opus 4.8, Claude Opus 5.5, Claude Fable 5
- No pricing tiers, request quotas, or usage limits altered
- Preview designation lost for that fast-mode variant with no stated successor

## Context & Practical Impact

Developers selecting models through Copilot plan documentation now see no reference to the Opus 4.8 fast-mode preview, so anyone who built habits or tooling around that labeled variant must reconcile against the remaining entries: Haiku 5.5, Opus 4.8, Opus 5.5, and Fable 5. The trade-off is clarity versus continuity: the docs simplify the roster, but the diff gives no deprecation notice, replacement mapping, or migration window, leaving buyers to infer whether fast mode moved into standard Opus 4.8 or was withdrawn outright. Confirm behavior in-product before assuming availability.

## Sources & Verification

- **Official URL:** https://docs.github.com/en/copilot/get-started/plans-for-github-copilot
- **Earlier Snapshot (2026-11-26T04:13:05+00:00):** `SHA256 750d02b73401804e63602e6e0a7e9eee99ddb0a2694847622fbb2d95b023901a`
- **Later Snapshot (2026-12-02T11:32:42+00:00):** https://web.archive.org/web/20250724084651id_/https://docs.github.com/en/copilot/get-started/plans-for-github-copilot (CDX `IWE5CS3ONZKTXUBTNL2F6T4OLLA2GZEU`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=github-copilot-plans
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/github-copilot-plans-2026-12-02.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
