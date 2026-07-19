# TRANSLATION_HELP_WANTED.md — AI Brain · Hong Kong · v0.1

## Community language + jurisdiction review call

AI Brain Hong Kong v0.1 ships its onboarding README in **English and Traditional Chinese**; the statute digests and interface remain English. Hong Kong law is bilingual; the Traditional Chinese layer is deferred until it can be reviewed against authoritative Hong Kong materials. Community reviewers from Hong Kong's legal practitioner base are welcomed for:

1. Native Hong Kong legal-register review of [`GETTING_STARTED.md`](GETTING_STARTED.md).
2. Future Traditional Chinese onboarding contributions for Hong Kong's bilingual legal environment.
3. Hong Kong solicitor or barrister review of statute digests + drafting templates for currency + accuracy against Hong Kong e-Legislation, Judiciary materials, Law Society materials, and Bar Association materials.

---

## How to help

1. **Pick a contribution area** from the table below.
2. **Read** the existing materials in this repo.
3. **Compare** against the current Hong Kong e-Legislation / Judiciary / regulator state.
4. **Fix** anything inaccurate, outdated, or unidiomatic.
5. **Submit a PR** with the title:
   - `fix(i18n): <language> onboarding draft` for new language onboarding.
   - `fix(law): <statute|template> currency review` for legal currency updates.
   - `fix(register): native Hong Kong legal-register review` for English review.

---

## Contribution areas

| Area | File / Folder | Status | Needs |
|---|---|---|---|
| English onboarding | [`GETTING_STARTED.md`](GETTING_STARTED.md) | AUTHORITATIVE for v0.1 | Hong Kong solicitor/barrister native-register review |
| Traditional Chinese onboarding | (not yet created) | deferred | Hong Kong practitioner translation + legal-register review |
| Court/practice form references | [`_drafting_data/`](_drafting_data/) | shipped where present | Verify against current Hong Kong Judiciary materials |
| Statute currency | [`_statute_corpus/`](_statute_corpus/) | shipped | Verify against current Hong Kong e-Legislation |
| Professional-conduct cross-refs | Various | shipped | Cross-check Law Society of Hong Kong + Hong Kong Bar Association materials |
| Family law currency | `_statute_corpus/s09-family-law.md` | shipped | Verify against current Cap. 179 / Cap. 192 materials |

## What to look for

- **Hong Kong-specific legal terminology**: split profession, "solicitor" vs "barrister", Court of Final Appeal, High Court (Court of Appeal + Court of First Instance), District Court, Magistrates' Courts.
- **Hong Kong citation format**: `[YYYY] HKCFA NN` · `[YYYY] HKCA NN` · `[YYYY] HKCFI NN` · `[YYYY] HKDC NN` · HKLRD/HKC/HKCFAR reports.
- **Professional-conduct registers**: solicitor-facing wording vs barrister-facing wording.
- **Form references**: verify against current Hong Kong Judiciary materials.
- **Statute citations**: Hong Kong e-Legislation (elegislation.gov.hk) authoritative.

---

## What we can't accept

- Translations of substantive legal advice (the templates are software anchors, not advice).
- Content that introduces internal codes, palace tags, or any maintainer-private references.
- PRs that move sensitive jurisdictional information into the public repo.

---

## Reporting issues

If you spot something that needs immediate attention but can't PR it yourself:

- 🐛 **File an issue** → [github.com/Wolfgangrush/ai-brain-hongkong/issues](https://github.com/Wolfgangrush/ai-brain-hongkong/issues)
- 💬 **General questions** → start a discussion in the repo
- 📚 **Authority verification** → [`KNOWLEDGE_PROVENANCE.md`](KNOWLEDGE_PROVENANCE.md) catalogues every authority cited

**Thank you for helping make AI Brain Hong Kong better for Hong Kong solicitors and barristers.**
