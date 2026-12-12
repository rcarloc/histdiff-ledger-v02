# Railway Pricing change (2026-12-12)

On 2026-12-12, Railway Pricing changed wording from "Sandboxes & VMs" to "VMs: sandboxes, cloud agents and Express".

## Verified Spec Changes (2026-12-10 -> 2026-12-12)

- Removed (2026-12-10): Sandboxes & VMs
- Removed (2026-12-10): Isolated Linux VMs for agents, builds, and untrusted code. Billed only for the CPU your sandbox actually uses and the memory it holds while running, never for the time it spends wa
- Removed (2026-12-10): $0.00001929 per GB / sec
- Added (2026-12-12): VMs: sandboxes, cloud agents and Express
- Added (2026-12-12): Isolated Linux VMs for sandboxes, cloud agents and Express runs. You pay for the CPU a VM uses and the memory it holds while it's awake, even when it's idle. Sleeping or destroyed 
- Added (2026-12-12): $20 per GB-month

## Sources & Verification

- **Official URL:** https://railway.com/pricing
- **Earlier Snapshot (2026-12-10T14:54:41+00:00):** https://web.archive.org/web/20261210145459id_/https://railway.com/pricing (CDX `LJMNSFGWX7UQPLTVFFJIKXMNXVLTCD6D`)
- **Later Snapshot (2026-12-12T06:19:38+00:00):** `SHA256 ba1c863510bd8f5a3a61688c38837b13333a84b3b901b0ebef7232a331cf72bf`
- **JSON API:** https://histdiff-ledger.pages.dev/api/diff?slug=railway-pricing
- **HTML Page:** https://histdiff-ledger.pages.dev/changes/railway-pricing-2026-12-12.html
- **Custom URL Verifier (Apify):** https://apify.com/accommodating_fuel/histdiff
