# KNOWLEDGE_PROVENANCE — AI Brain · Hong Kong · Solo · v0.1

This file maps every domain claim in the codebase to its source. The CORPUS-AS-VERIFIER-NOT-SOURCE doctrine applies — every assertion traces to a specific research file.

## v0.1 corpus + drafting surfaces (added 2026-05-20)

- **Statute corpus** lives in [`_statute_corpus/`](_statute_corpus/) — 18 Hong Kong digests + [INDEX.md](_statute_corpus/INDEX.md) + [_STATUTE_CORPUS_SUMMARY.md](_statute_corpus/_STATUTE_CORPUS_SUMMARY.md). Each digest's first non-title line is its `PROVENANCE: CITED:_statute_corpus/_research/hk-statute-research-2026-07-19.md` header or a digest-specific provenance header. Topic-level depth in v0.1; section-text verbatim depth deferred per [BLOCKERS.md](BLOCKERS.md) B2.
- **Drafting scaffolds** live in [`examples/drafting/`](examples/drafting/). Each template's `PROVENANCE: CITED:_research/` header should list every research file the template draws on (court forms + civil procedure + citation format).
- **Audit ledger** at [AUDIT_v0.1.md](AUDIT_v0.1.md) records the §4 Pre-Ship Checklist outcomes line-by-line.
- **Firewall scan record** at [PII_SCAN_v0.1.md](PII_SCAN_v0.1.md) documents the v0.1 sweep. The current workspace includes a Ruff pre-push hook at `scripts/hooks/pre-push`; no standalone leak-check script is present here.

**Language:** v0.1 ships a **bilingual onboarding README (English + Traditional Chinese)**; the statute-digest corpus and software interface remain **English-only**. Hong Kong law is bilingual; the Traditional Chinese layer is deferred until it can be reviewed against authoritative Hong Kong materials.

## Provenance categories

- **CITED:<filename>** — backed by a specific file in `_research/` or `_statute_corpus/_research/` that the verifier can inspect. ALL Hong Kong domain claims use this.
- **STUB** — placeholder for v0.2+ where real content lands. Flag with `# PROVENANCE: STUB — fill in v0.2`.

(Note: Unlike the India build, Hong Kong does NOT permit `TRAINED` provenance. The publisher cannot verify Hong Kong law from memory; the research files are the verification surface.)

## v0.1 claim ledger

### Court hierarchy (in `ailawfirm_hongkong/core/ontology.py` — `HongKongCourt` enum)

| Claim | Provenance |
|---|---|
| Court of Final Appeal is the final appellate court | CITED:_statute_corpus/_research/hk-statute-research-2026-07-19.md |
| High Court includes the Court of Appeal and Court of First Instance | CITED:_statute_corpus/_research/hk-statute-research-2026-07-19.md |
| District Court and Magistrates' Courts are distinct lower-court forums | CITED:_statute_corpus/_research/hk-statute-research-2026-07-19.md |
| HKIAC-seated arbitration is covered through the Arbitration Ordinance (Cap. 609) digest | CITED:_statute_corpus/s18-arbitration-ordinance.md |

### Statute registry (in `core/ontology.py` — `HongKongStatute` enum)

| Statute | Provenance |
|---|---|
| Personal Data (Privacy) Ordinance (Cap. 486) | CITED:_statute_corpus/s01-pdpo-data-protection.md |
| Contract Law: Sale of Goods (Cap. 26), Control of Exemption Clauses (Cap. 71), Misrepresentation (Cap. 284), common law | CITED:_statute_corpus/s02-contract-law-overview.md |
| Companies Ordinance (Cap. 622) | CITED:_statute_corpus/s03-companies-ordinance.md |
| Criminal law: Crimes Ordinance (Cap. 200), Offences against the Person Ordinance (Cap. 212), Theft Ordinance (Cap. 210) | CITED:_statute_corpus/s04-criminal-law.md |
| Evidence Ordinance (Cap. 8) | CITED:_statute_corpus/s05-evidence-ordinance.md |
| Limitation Ordinance (Cap. 347) | CITED:_statute_corpus/s06-limitation-ordinance.md |
| Legal Practitioners Ordinance (Cap. 159) — split profession | CITED:_statute_corpus/s07-legal-practitioners.md |
| Probate & Administration Ordinance (Cap. 10) + Wills Ordinance (Cap. 30) | CITED:_statute_corpus/s08-probate-wills.md |
| Matrimonial Causes Ordinance (Cap. 179) + Matrimonial Proceedings and Property Ordinance (Cap. 192) | CITED:_statute_corpus/s09-family-law.md |
| Employment Ordinance (Cap. 57) | CITED:_statute_corpus/s10-employment-ordinance.md |
| Tort law + Occupiers Liability Ordinance (Cap. 314) | CITED:_statute_corpus/s11-tort-law-overview.md |
| Conveyancing and Property Ordinance (Cap. 219) + Landlord and Tenant (Consolidation) Ordinance (Cap. 7) | CITED:_statute_corpus/s12-property-land-law.md |
| Insolvency: Companies (Winding Up and Miscellaneous Provisions) Ordinance (Cap. 32) + Bankruptcy Ordinance (Cap. 6) | CITED:_statute_corpus/s13-insolvency.md |
| Mental Health Ordinance (Cap. 136) | CITED:_statute_corpus/s14-mental-health.md |
| Consumer protection: Trade Descriptions Ordinance (Cap. 362) + Unconscionable Contracts Ordinance (Cap. 458) | CITED:_statute_corpus/s15-consumer-protection.md |
| Copyright Ordinance (Cap. 528) | CITED:_statute_corpus/s16-copyright-ordinance.md |
| Electronic Transactions Ordinance (Cap. 553) | CITED:_statute_corpus/s17-eta-electronic-transactions.md |
| Arbitration Ordinance (Cap. 609) | CITED:_statute_corpus/s18-arbitration-ordinance.md |

### Professional Conduct

| Rule / source | Provenance |
|---|---|
| Hong Kong Solicitors' Guide to Professional Conduct (Law Society of Hong Kong) | CITED:_statute_corpus/s07-legal-practitioners.md |
| Solicitors' Practice Promotion Code (Law Society of Hong Kong) | CITED:_statute_corpus/s07-legal-practitioners.md |
| Code of Conduct of the Bar (Hong Kong Bar Association) | CITED:_statute_corpus/s07-legal-practitioners.md |
| Solicitors' Accounts Rules — client money handling (compliance gate) | CITED:_statute_corpus/s07-legal-practitioners.md |

### Citation formats (in `mcp_tools/citation_validator.py`)

| Format | Example | Provenance |
|---|---|---|
| HKCFA | `[2024] HKCFA 12` | CITED:_statute_corpus/_research/hk-statute-research-2026-07-19.md |
| HKCA | `[2024] HKCA 12` | CITED:_statute_corpus/_research/hk-statute-research-2026-07-19.md |
| HKCFI | `[2024] HKCFI 89` | CITED:_statute_corpus/_research/hk-statute-research-2026-07-19.md |
| HKDC | `[2024] HKDC 89` | CITED:_statute_corpus/_research/hk-statute-research-2026-07-19.md |
| HKLRD / HKC / HKCFAR reports | `(2023) 3 HKCFAR 42` | CITED:_statute_corpus/_research/hk-statute-research-2026-07-19.md |

### Compliance (compliance_agent keyword set)

| Concern | Provenance |
|---|---|
| PDPO / PCPD privacy risk flags | CITED:_statute_corpus/s01-pdpo-data-protection.md |
| Hong Kong solicitor and barrister conduct-risk flags | CITED:_statute_corpus/s07-legal-practitioners.md |
| Arbitration / HKIAC-seated dispute-resolution flags | CITED:_statute_corpus/s18-arbitration-ordinance.md |

### Calendar / cause-list

| Claim | Provenance |
|---|---|
| HKT timezone label for calendar entries (+08:00 offset) | CITED:_statute_corpus/_research/hk-statute-research-2026-07-19.md |
| Court/forum labels in calendar entries use Hong Kong courts | CITED:_statute_corpus/_research/hk-statute-research-2026-07-19.md |

## Currency warnings (auto-flagged from research summary)

These areas must be re-verified before any v0.2+ encoding:
1. **PDPO / PCPD guidance** — verify current PCPD AI and generative-AI guidance.
2. **Professional conduct** — verify current Law Society and Bar Association conduct materials.
3. **Arbitration** — verify current Arbitration Ordinance (Cap. 609), HKIAC materials, and any court-practice updates.
4. **Bilingual layer** — Traditional Chinese legal text is deferred and must be reviewed before release.

## Known gaps (from research summary)

1. **Specific court and tribunal form numbers** for niche applications — verify against current Hong Kong Judiciary materials.
2. **Local profession customs / hearing protocol** — tacit knowledge, not fully captured in statute digests.
3. **Traditional Chinese legal layer** — deferred from v0.1.

These gaps are flagged in v0.1 with STATUS markers. v0.2+ planning will address.

## Verification protocol

Before any v0.1 → v0.2 transition, the publisher reviews this file. Items flagged CURRENCY WARNING are re-verified against current Hong Kong e-Legislation + Judiciary website + regulator websites. Items flagged STUB get filled with CITED content.

## What this file is NOT

- Not a comprehensive Hong Kong legal database — that's a downstream goal
- Not a substitute for a practitioner's own research — the tool MUST NOT be presented as a source of legal advice
- Not a fixed document — every change in domain content updates this file in the same commit
