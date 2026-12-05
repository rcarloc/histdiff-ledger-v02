# Anthropic launches beta Terraform provider December 2026

Anthropic added a December 3, 2026 release note launching a beta Terraform provider, absent from the December 2, 2026 page. The provider manages organization resources and Claude Managed Agents resources, with broader coverage on Google Cloud and AWS and a narrower Bedrock set. Source: https://docs.anthropic.com/en/release-notes/overview.

## Verified Spec Changes (2026-12-02 -> 2026-12-04)

- Before the update, no Terraform provider was listed; after December 3, 2026, a beta provider is installable from the Terraform Registry as anthropics/anthropic.
- Organization management was not described; the provider now manages workspaces, service accounts, Workload Identity Federation issuers, and federation rules.
- Claude Managed Agents infrastructure was not represented; the provider now manages agents, environments, vaults, and skills.
- Platform coverage was unstated; Google Cloud Anthropic-managed and Claude Platform on AWS support many resources, while the Bedrock list is agents, memory stores, and memories.

## Context & Practical Impact

For developers, the beta provider turns Claude Platform and Managed Agents setup into repeatable infrastructure-as-code, reducing manual console work and configuration drift across workspaces and agent environments. Buyers gain an early automation path, but should weigh beta status, possible breaking changes, and uneven platform coverage. Google Cloud and AWS offer broader resource management, while Bedrock supports a smaller set. Teams should pin provider versions, validate the support matrix, and keep manual fallbacks during adoption.

## Sources & Verification

- **Official URL:** https://docs.anthropic.com/en/release-notes/overview
- **Earlier Snapshot (2026-12-02T11:32:42+00:00):** `SHA256 e342a176d98369933d69e221c334df98129b39987ab34bbfc86e654eb523277e`
- **Later Snapshot (2026-12-04T01:33:27+00:00):** `SHA256 3e535569ab99ad7bb202c35dba5d45ad978eefd5d3a38c4e03abacee68adf446`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=anthropic-release-notes
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/anthropic-release-notes-2026-12-04.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
