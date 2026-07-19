# Changelog

## [0.1.1] — 2026-06-05 · Dual-mode disclosure refinement (localised for Hong Kong documentation on 2026-07-19)

### Changed
- **README.md** — refined headline tagline, "Why this exists" closing line, tier table rows (Local Ollama · DeepSeek · Claude/Gemini), and "Privacy & Data Handling — what stays where" section to honestly disclose the dual-mode architecture (local-default · cloud-optional) and the role of the internalised Pseudonymisation Gateway as the structural privacy primitive when cloud mode is invoked.

  **PDPO / professional-conduct cloud-mode risk** is now explicitly framed dual-mode:
  - Local Ollama tier: no cloud transmission by the tool.
  - Cloud tier: Gateway sanitisation is a technical safeguard; it does NOT discharge the user's PDPO, client-consent, or professional-conduct obligations.

  Professional confidentiality remains the practitioner's responsibility in either configuration.

  Hong Kong solicitor/barrister conduct materials, PDPO/PCPD guidance, AML/KYC, and client-money risk categories are named as overlays that apply atop the dual-mode architecture.

  Prior wording overstated by treating local-only as architectural fact across all tiers; the architecture is in fact **local-default with cloud-optional + Gateway-sanitised cloud transmission**.

### Why this matters
A Hong Kong solicitor or barrister relying on the prior *"Your data stays on your machine"* line who configured a cloud-LLM provider for PDPO-sensitive work would have been misled about the cloud-transfer and confidentiality surface. The refinement is honest disclosure: the Gateway is a privacy primitive, but it does not replace practitioner verification of PDPO and conduct obligations.

### Unchanged
- All agents, tests, getting-started guides, and the Pseudonymisation Gateway itself are unchanged. The Hong Kong docs now describe the 18-digest Hong Kong statute corpus. This is a documentation + privacy-disclosure-honesty refinement, not a behavioural change.
