# Hong Kong Statute Corpus — Index

This index tracks the Tier-1 statutes digested for the Hong Kong AI Brain corpus (v0.1).

Each digest carries a `PROVENANCE: CITED:<research-file>` header tracing the underlying public-source research. The substrate for every digest is Hong Kong e-Legislation (**elegislation.gov.hk**) plus authoritative regulator and judiciary sources (PCPD · Companies Registry · Judiciary · Department of Justice · Law Society of Hong Kong · Hong Kong Bar Association · Intellectual Property Department · Customs & Excise).

**Language:** English-only (v0.1). Hong Kong law is bilingual (English + Traditional Chinese, both authoritative under the Official Languages Ordinance Cap. 5); the Chinese layer is deferred to a later version — declared in KNOWLEDGE_PROVENANCE.

**Research provenance:** [_research/hk-statute-research-2026-07-19.md](./_research/hk-statute-research-2026-07-19.md) — agy-gathered, Maitreyi-verified (Cap-level confirmed; section-text confirmed per digest at write).

## Collected Statutes (v0.1)

- [x] **s01 — Personal Data (Privacy) Ordinance (Cap. 486)** + PCPD AI Model Framework (2024) — [s01-pdpo-data-protection.md](./s01-pdpo-data-protection.md) ✅ authored (minimax) + verified-clean (Maitreyi)
- [x] **s02 — Contract Law (Sale of Goods Cap. 26 + Control of Exemption Clauses Cap. 71 + Misrepresentation Cap. 284 + common law)** — [s02-contract-law-overview.md](./s02-contract-law-overview.md)
- [x] **s03 — Companies Ordinance (Cap. 622)** — [s03-companies-ordinance.md](./s03-companies-ordinance.md)
- [x] **s04 — Criminal Law (Crimes Cap. 200 + Offences against the Person Cap. 212 + Theft Cap. 210)** — [s04-criminal-law.md](./s04-criminal-law.md)
- [x] **s05 — Evidence Ordinance (Cap. 8)** — [s05-evidence-ordinance.md](./s05-evidence-ordinance.md)
- [x] **s06 — Limitation Ordinance (Cap. 347)** — [s06-limitation-ordinance.md](./s06-limitation-ordinance.md)
- [x] **s07 — Legal Practitioners Ordinance (Cap. 159) — split profession** — [s07-legal-practitioners.md](./s07-legal-practitioners.md)
- [x] **s08 — Probate & Administration (Cap. 10) + Wills Ordinance (Cap. 30)** — [s08-probate-wills.md](./s08-probate-wills.md)
- [x] **s09 — Family Law (Matrimonial Causes Cap. 179 + Matrimonial Proceedings & Property Cap. 192)** — [s09-family-law.md](./s09-family-law.md)
- [x] **s10 — Employment Ordinance (Cap. 57)** — [s10-employment-ordinance.md](./s10-employment-ordinance.md)
- [x] **s11 — Tort Law (common law + Occupiers Liability Cap. 314)** — [s11-tort-law-overview.md](./s11-tort-law-overview.md)
- [x] **s12 — Property & Land (Conveyancing & Property Cap. 219 + Landlord & Tenant (Consolidation) Cap. 7)** — [s12-property-land-law.md](./s12-property-land-law.md)
- [x] **s13 — Insolvency (Companies (Winding Up & Misc. Provisions) Cap. 32 + Bankruptcy Cap. 6)** — [s13-insolvency.md](./s13-insolvency.md)
- [x] **s14 — Mental Health Ordinance (Cap. 136)** — [s14-mental-health.md](./s14-mental-health.md)
- [x] **s15 — Consumer Protection (Trade Descriptions Cap. 362 + Unconscionable Contracts Cap. 458)** — [s15-consumer-protection.md](./s15-consumer-protection.md)
- [x] **s16 — Copyright Ordinance (Cap. 528)** — [s16-copyright-ordinance.md](./s16-copyright-ordinance.md)
- [x] **s17 — Electronic Transactions Ordinance (Cap. 553)** — [s17-eta-electronic-transactions.md](./s17-eta-electronic-transactions.md)
- [x] **s18 — Arbitration Ordinance (Cap. 609) — HKIAC / UNCITRAL Model Law** — [s18-arbitration-ordinance.md](./s18-arbitration-ordinance.md)

_(checkboxes flip to [x] as each digest is authored + verified)_

## Coverage map (Tier-1 by practice area)

| Practice area | Primary digest(s) |
|---|---|
| Data protection / privacy / AI | s01 |
| Commercial / contracts | s02, s17 |
| Corporate / regulatory | s03, s13 |
| Crime / regulatory enforcement | s04, s05 |
| Civil procedure / limitation | s05, s06 |
| Solicitor & barrister regulation | s07 |
| Wills / estates / capacity | s08, s14 |
| Family | s09 |
| Employment | s10 |
| Tort / personal injury / occupiers | s11 |
| Property / conveyancing / tenancy | s12 |
| Consumer | s15 |
| IP | s16 |
| Dispute resolution / arbitration | s18 |

## Key Hong Kong divergences from the Singapore base (build notes)
- **PDPO ≠ PDPA**: 6 Data Protection Principles (not 9 obligations); **no mandatory general breach-notification regime** (voluntary only — the sharpest contrast with SG's NDB); s.33 cross-border transfer restriction enacted but **never commenced**; 2021 **anti-doxxing** offences (ss.64A–64G).
- **Split legal profession** (solicitors + barristers) vs SG's fused profession.
- **No single Penal Code** — criminal law across Crimes / OAPO / Theft Ordinances.
- **Sedition** moved out of Crimes Ordinance → Safeguarding National Security Ordinance 2024.
- **Arbitration** (Cap. 609, UNCITRAL Model Law) elevated to its own digest — HKIAC is Hong Kong's signature legal-services strength.
