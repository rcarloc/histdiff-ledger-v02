# Apify agentic Actor payments add MPP and card, 2026

Between 2026-11-27 and 2026-12-01, Apify's pricing page at https://apify.com/pricing expanded anonymous agent payment for Actor runs from x402-only to x402, MPP, or card. The FAQ changed from requiring a crypto wallet to accepting stablecoins over x402/MPP or a card, with no account or human sign-up; prepaid balance, temporary spend-capped API token, per-run metering, and expiry on unused balance remain unchanged.

## Verified Spec Changes (2026-11-27 -> 2026-12-01)

- Payment methods for agent-run Actors: x402 crypto only -> x402, MPP, or card
- FAQ payment requirement: autonomous agent with a crypto wallet -> autonomous agent paying via stablecoins or card
- Target audience expanded: crypto wallet holders -> cardholders without crypto
- Unchanged: single payment at agi.apify.com, temporary API token with fixed spend cap, per-run metering, unused balance expires with token
- Unchanged: no Apify account and no human sign-up required

## Context & Practical Impact

The change lowers the barrier for autonomous agents by removing the crypto-only constraint on prepaid Actor runs, letting buyers use a card while keeping the same spend-capped temporary token model. Developers integrating agentic workflows at agi.apify.com gain a fallback payment rail, though unused prepaid balance still expires with the token, so cost planning favors right-sized top-ups. No pricing, quota, or plan tiers changed; only the accepted payment protocols and card option were broadened.

## Sources & Verification

- **Official URL:** https://apify.com/pricing
- **Earlier Snapshot (2026-11-27T21:48:03+00:00):** `SHA256 630f76ebf397c4068334557d51cb70b0d5f5e1de46d90274d3e9fa545d420a45`
- **Later Snapshot (2026-12-01T03:31:08+00:00):** https://web.archive.org/web/20261201033130id_/https://apify.com/pricing (CDX `ZY3ROQOPY5WG3PG3K3RJQHPAMYHCDJBD`)
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=apify-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/apify-pricing-2026-12-01.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
