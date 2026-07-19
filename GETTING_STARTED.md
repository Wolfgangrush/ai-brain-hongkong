# Getting Started — AI Brain for Hong Kong Lawyers · v0.1

**🙏 Welcome — your AI Brain begins here.**

This guide takes you from zero to running your own AI-powered Hong Kong practice OS in about 30 minutes.

---

## What this is

AI Brain Hong Kong is a **memory-first practice management assistant** for Hong Kong solicitors and barristers. It runs entirely on your machine — no cloud, no API keys (for the local-first mode), no telemetry. Your case files never leave your computer.

Built on MemPalace (MIT), it remembers your matters, checks deadlines, validates Hong Kong citations + Hong Kong e-Legislation references, looks up Hong Kong courts (Court of Final Appeal · High Court: Court of Appeal + Court of First Instance · District Court · Magistrates' Courts), syncs your practice calendar to ICS, and flags compliance risks under Hong Kong solicitor and barrister conduct materials, the Legal Practitioners Ordinance (Cap. 159), and the PDPO.

**It does NOT:** perform judicial reasoning, predict case outcomes, or draft substantive legal arguments. See [`DISCLAIMER.md`](DISCLAIMER.md) for professional-conduct positioning + PDPO analysis + UPL exclusion.

---

## Before you start

You need:
- macOS, Linux, or WSL2 on Windows
- Python 3.9 or later
- Terminal (Terminal.app, iTerm2, GNOME Terminal, etc.)
- 30 minutes of focus

---

## Install (one command)

```bash
# Clone the repo
cd ~/Desktop
git clone https://github.com/Wolfgangrush/ai-brain-hongkong.git
cd ai-brain-hongkong

# Install in development mode
pip install -e .

# Connect to your AI brain (choose ONE — see MODEL_SETUP.md for full options)
python3 -m ailawfirm_hongkong connect-local
```

That's it. You now have a Hong Kong practice OS running on your laptop.

---

## What you get out of the box

**Statute corpus** (`_statute_corpus/`) — 18 Hong Kong statute digests:
- Personal Data (Privacy) Ordinance (Cap. 486) · Contract/Sale of Goods/Exemption Clauses/Misrepresentation · Companies Ordinance (Cap. 622)
- Crimes Ordinance (Cap. 200) / Offences against the Person Ordinance (Cap. 212) / Theft Ordinance (Cap. 210) · Evidence Ordinance (Cap. 8) · Limitation Ordinance (Cap. 347)
- Legal Practitioners Ordinance (Cap. 159) · Probate/Wills · Matrimonial Causes Ordinance (Cap. 179) and Matrimonial Proceedings and Property Ordinance (Cap. 192)
- Employment Ordinance (Cap. 57) · Tort/Occupiers Liability · Property/Land · Insolvency · Mental Health · Consumer Protection
- Copyright Ordinance (Cap. 528) · Electronic Transactions Ordinance (Cap. 553) · Arbitration Ordinance (Cap. 609)

**Drafting corpus** (`_drafting_data/`) — Hong Kong drafting scaffolds/templates where present:
- Pleadings · motions (summary judgment · Mareva · Anton Piller · stay)
- Disclosure + privilege log · expert evidence · enforcement (WSS · garnishee · EJD)
- Appeals · skeleton arguments · counsel briefing · judicial review
- Trial documentation · arbitration / ADR
- Insolvency · tribunals
- Commercial backbone · PDPO-aware privacy materials

**Research substrate** (`_research/`) — court hierarchy · civil/criminal procedure · statute overviews · solicitor/barrister conduct materials · citation format.

---

## First-run checklist

1. ✅ **Install** — `pip install -e .`
2. ✅ **Pick an AI brain** — Claude / OpenAI / DeepSeek / Gemini paid / local Llama / local Qwen. See [`MODEL_SETUP.md`](MODEL_SETUP.md).
3. ✅ **Read disclaimers** — [`DISCLAIMER.md`](DISCLAIMER.md) + [`NO_PII_NO_DATA.md`](NO_PII_NO_DATA.md).
4. ✅ **Audit checklist** — [`AUDIT_v0.1.md`](AUDIT_v0.1.md) walks the LEGAL_EXPOSURE_PLAYBOOK v0.1 compliance.
5. ✅ **Privacy** — read [`PII_SCAN_v0.1.md`](PII_SCAN_v0.1.md) for the Pseudonymisation Gateway design.
6. ✅ **Start using** — `python3 -m ailawfirm_hongkong --help` for commands.

---

## Privacy + professional conduct

The system applies a three-layer privacy firewall before any text leaves your machine when using a cloud-API brain (substitution → LLM-blind → re-substitution). The Publisher [wolfgang_rush](https://github.com/Wolfgangrush) never sees your case facts, party names, financial figures, or generated outputs.

For sensitive personal data, privileged strategy, health data, criminal-record material, or political-opinion material, prefer the local-LLM track (no data leaves your machine, ever) or wait for v0.3+ true-air-gap mode. See [`DISCLAIMER.md`](DISCLAIMER.md) for the full Hong Kong professional-conduct + UPL exclusion analysis.

---

## Reporting issues + contributing

- 🐛 **Bug reports** → file an issue at [github.com/Wolfgangrush/ai-brain-hongkong/issues](https://github.com/Wolfgangrush/ai-brain-hongkong/issues)
- 💬 **General questions** → start a discussion in the repo
- 🌐 **Translation reviews** → [`TRANSLATION_HELP_WANTED.md`](TRANSLATION_HELP_WANTED.md)
- 📚 **Authority verification** → [`KNOWLEDGE_PROVENANCE.md`](KNOWLEDGE_PROVENANCE.md) catalogues every authority cited

---

## Next steps

- Read [`SCOPE.md`](SCOPE.md) — what's IN scope (v0.1) and what's NOT (deferred to v0.2/v0.3/v0.4+).
- Read [`SECURITY.md`](SECURITY.md) — security architecture + supply-chain audit.
- Browse [`_drafting_data/00_DRAFTING_INDEX.md`](_drafting_data/00_DRAFTING_INDEX.md) — full template inventory.
- Browse [`_statute_corpus/INDEX.md`](_statute_corpus/INDEX.md) — full statute digest inventory.

**You're ready. Welcome to your AI Brain — Hong Kong edition.**
