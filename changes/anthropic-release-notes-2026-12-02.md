# Anthropic 2026 notes add Bedrock agents, remove Fable 5.2

As of December 2, 2026, Anthropic's release notes add a December 1, 2026 entry launching Claude Managed Agents in beta on Amazon Bedrock, operated and billed by AWS with IAM access control. The same diff removes the November 9, 2026 Claude Fable 5.2 and Mythos 5.2 launch text, including 1M-token context, 128k output, $8/$40 per MTok pricing, and prefix-check enforcement. URL: https://docs.anthropic.com/en/release-notes/overview

## Verified Spec Changes (2026-12-01 -> 2026-12-02)

- No December 1 entry before -> December 1, 2026 entry announces Claude Managed Agents beta on Amazon Bedrock.
- Prior text named no Bedrock operator -> AWS operates the beta, bills usage, and controls access through AWS IAM.
- November 9 entry previously documented Claude Fable 5.2 and Mythos 5.2 launch details -> those launch details are removed in the after version.
- Removed text listed 1M-token context, 128k max output, always-on adaptive thinking, and $8/$40 per MTok pricing -> pricing and capability specifications no longer appear in this diff.
- Removed text described prefix-check enforcement and 400 errors for edited prefixes -> prefix-mismatch guidance is absent from the after version.

## Context & Practical Impact

Teams building on Anthropic now have a Managed Agents beta through Amazon Bedrock, potentially simplifying deployment while moving billing and access governance to AWS. That can ease procurement for AWS-centric buyers but adds dependence on AWS IAM and billing workflows. The removal of the Fable 5.2 and Mythos 5.2 launch details makes this page unreliable for confirming model capabilities, pricing, or prefix-check behavior, so developers should verify those specifications in model-specific documentation before migrating or budgeting.

## Sources & Verification

- **Official URL:** https://docs.anthropic.com/en/release-notes/overview
- **Earlier Snapshot (2026-12-01T03:31:08+00:00):** `SHA256 6ac938922c6ebd04d3f1572ff096a5aac751fc70673b37f553888b533871dde9`
- **Later Snapshot (2026-12-02T11:32:42+00:00):** `SHA256 e342a176d98369933d69e221c334df98129b39987ab34bbfc86e654eb523277e`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=anthropic-release-notes
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/anthropic-release-notes-2026-12-02.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
