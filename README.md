<div align="center">

<img src="docs/banner.png" width="820"/>

**A local-first terminal brain for Hong Kong solicitors and barristers.**

Visit the live site: [wolfgangrush.github.io](https://wolfgangrush.github.io)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Local-first](https://img.shields.io/badge/local--first-yes-blue.svg)](#)
[![Built for Hong Kong lawyers](https://img.shields.io/badge/built_for-Hong_Kong_lawyers-red.svg)](#)
[![Anti-fabrication](https://img.shields.io/badge/principle-anti--fabrication-orange.svg)](#)

</div>

# AI Brain for Hong Kong Lawyers — SOLO edition

> **Free practice OS for a Hong Kong solicitor or barrister. Terminal-native. Cloud-LLM behind a PII pseudonymisation gateway (a local-model tier is the next milestone, not yet wired). MIT-licensed. Built on [MemPalace](https://github.com/MemPalace/mempalace).**

> ### ⚠️ Local-model tier is NOT wired yet (2026-08-16)
> The local Ollama tier described below is **not implemented in this release** — no code path
> routes inference to Ollama, so nothing in this repository currently delivers the
> "nothing leaves your laptop" position, and no regulatory duty here is satisfied by *absence of
> transmission* today. The **cloud path and its pseudonymisation gateway are real** (wired on
> every egress, covered by tests). Assume every AI answer is cloud-processed until this notice is
> removed. See `MODEL_SETUP.md`.



**For qualified legal professionals only.** Hong Kong has a **split legal profession**. Solicitors are regulated by the Law Society of Hong Kong. Barristers are regulated by the Hong Kong Bar Association. This project is for Hong Kong solicitors and barristers using an open-source software assistant in their own work, and for supervised staff working under them. **If you are not a qualified legal professional, do not use this tool to produce client-facing legal work.** Read [DISCLAIMER.md](DISCLAIMER.md) before installation.

**Edition:** SOLO · **License:** MIT · **Publisher:** [wolfgang_rush](https://github.com/Wolfgangrush) — an Indian advocate (High Courts of India, India), **not admitted in Hong Kong**. This is a software publication for Hong Kong legal practitioners. · **Engine:** Built on [MemPalace](https://github.com/MemPalace/mempalace) (MIT)

> ⚠️ **AI can make mistakes. Always verify the output.**
>
> This software generates assistive drafts, summaries, routes, and suggestions only. Every legal claim, citation, statute reference, procedural step, deadline calculation, and ground of relief must be independently verified by a qualified Hong Kong practitioner before filing, advising a client, or relying on the output. The publisher accepts no liability for outputs used without verification.

> 🛡️ **Privacy primitive: PII pseudonymisation before cloud AI.** The audited gateway pseudonymises client identifiers **BEFORE any cloud-AI call**, including validated Hong Kong Identity Card numbers, Hong Kong phone numbers, and Hong Kong neutral-citation case numbers. The gateway retains cross-jurisdiction identifiers for Hong Kong matters touching Singapore or India parties. Local mode remains the cleanest privacy posture: no cloud-AI call is made.

> **🧠 AI Brain that LEARNS.** Every session can make the next one more useful. `/retrospective` saves what the firm learned at session end; `/wake` loads accumulated context the next time you start. Treat that memory as software assistance, not authority.

---

## 🧭 What works today

This is the SOLO terminal edition. You talk to it from the command line, or from a host CLI opened inside this repo.

| Command | What it does |
|---|---|
| `ailawfirm-hongkong reception` | **"turn it on"** — greet, systems-check, and load retrospective memory |
| `ailawfirm-hongkong ask "<question>"` | one-shot query routed through the brain |
| `ailawfirm-hongkong chat` | interactive session; keep asking and the brain routes for you |
| `ailawfirm-hongkong recap` | recent-session retrospective memory |

Several specialist agents are **v0.1 skeletons**. Their structure is present, but substantive answers come from the connected LLM host and must be verified. This is software for a Hong Kong practitioner, not a substitute practitioner.

---

## 🌐 Choose your language

| Script | Language | Audience | Guide |
|---|---|---|---|
| English | **English** | Working language | [GETTING_STARTED.md](GETTING_STARTED.md) |
| 繁體中文 | **Traditional Chinese (Hong Kong)** | Full README available | [**README.zh-Hant.md**](README.zh-Hant.md) |

> **Honest note:** the onboarding **README ships in both English and Traditional Chinese** (Hong Kong's official languages under the Basic Law Art. 9). The **statute-digest corpus and software interface remain English** in v0.1; the ordinance names in the Chinese README use the **official Traditional Chinese titles from elegislation.gov.hk**, but the full Chinese legal-digest layer is deferred until practitioner-reviewed.

---

## 📖 The Hong Kong law knowledge inside (v0.1 statute corpus)

The `_statute_corpus/` folder contains an **18-digest Tier-1 Hong Kong statute corpus**. Every Chapter number below was cross-checked against Hong Kong e-Legislation (`elegislation.gov.hk`).

These are **topic-level digests for orientation**. Section-text verification is pending final verification. They are **not legal advice**. Always verify against Hong Kong e-Legislation before relying on any proposition.

Compact coverage:

| Area | Coverage |
|---|---|
| Data protection & AI | Personal Data (Privacy) Ordinance (Cap. 486) + PCPD **"AI: Model Personal Data Protection Framework"** (2024) |
| Contract | Sale of Goods Ordinance (Cap. 26) · Control of Exemption Clauses Ordinance (Cap. 71) · Misrepresentation Ordinance (Cap. 284) |
| Companies | Companies Ordinance (Cap. 622) |
| Criminal | Crimes Ordinance (Cap. 200) · Offences against the Person Ordinance (Cap. 212) · Theft Ordinance (Cap. 210). Hong Kong has no single penal code. |
| Evidence | Evidence Ordinance (Cap. 8) |
| Limitation | Limitation Ordinance (Cap. 347) |
| Legal profession | Legal Practitioners Ordinance (Cap. 159) |
| Probate & wills | Probate and Administration Ordinance (Cap. 10) · Wills Ordinance (Cap. 30) |
| Family | Matrimonial Causes Ordinance (Cap. 179) · Matrimonial Proceedings and Property Ordinance (Cap. 192) |
| Employment | Employment Ordinance (Cap. 57) |
| Tort & premises | Tort overview + Occupiers Liability Ordinance (Cap. 314) |
| Property | Conveyancing and Property Ordinance (Cap. 219) · Landlord and Tenant (Consolidation) Ordinance (Cap. 7). Hong Kong land is leasehold; no freehold. |
| Insolvency | Companies (Winding Up and Miscellaneous Provisions) Ordinance (Cap. 32) · Bankruptcy Ordinance (Cap. 6) |
| Mental health | Mental Health Ordinance (Cap. 136) |
| Consumer | Trade Descriptions Ordinance (Cap. 362) · Unconscionable Contracts Ordinance (Cap. 458) |
| Copyright | Copyright Ordinance (Cap. 528) |
| Electronic transactions | Electronic Transactions Ordinance (Cap. 553) |
| Arbitration | Arbitration Ordinance (Cap. 609) · HKIAC · UNCITRAL Model Law · HK-Mainland interim-measures arrangement as a signature Hong Kong arbitration advantage |

Start at [_statute_corpus/INDEX.md](_statute_corpus/INDEX.md), then verify against `elegislation.gov.hk`.

---

## 💛 Why this exists

Hong Kong solo practitioners face a dense, split-profession operating environment:

- **Separate professional branches** — solicitors regulated by the Law Society of Hong Kong; barristers regulated by the Hong Kong Bar Association.
- **Courts, forums, and arbitration** — ordinary courts, specialist forums, and HKIAC-seated arbitration.
- **Privacy and conduct duties** — PDPO, PCPD guidance, solicitor and barrister conduct materials, and client-money rules where applicable.
- **Principle-based data protection** — the PDPO does **not** impose a mandatory general breach-notification regime, unlike some jurisdictions.
- **Bilingual law** — v0.1 is English-only and must be verified against Hong Kong e-Legislation.
- **Leasehold land** — Hong Kong land is leasehold; do not import freehold assumptions from other jurisdictions.

Large firms have teams to navigate this complexity. Solo solicitors and barristers do not. This project exists so a Hong Kong legal practitioner can run a local-first second brain in the terminal, keep control of matter data, and use cloud AI only behind an audited pseudonymisation layer when the practitioner decides that is appropriate.

---

## 🧠 What's inside — specialists who live in your terminal

| # | Specialist | What they do for you |
|---|---|---|
| 🧠 | **The Receptionist (brain)** | Listens to what you say, classifies the request, and routes it to the right specialist. |
| 📂 | **The Matter Manager** | Holds active matter context locally: parties, prayers, hearings, orders, and draft state where present. |
| 📜 | **The Citation Clerk** | Parses Hong Kong citations and neutral-citation case numbers. The PII gateway covers all 12 Practice Direction 5.5 court codes. |
| 🏛️ | **The Court Registrar** | Helps orient court/forum questions at topic level. Court details must be verified before reliance. |
| ✍️ | **The Drafting Assistant** | Points to drafting scaffolds and templates where present. Verify every procedural claim against current Hong Kong materials before filing. |
| 📚 | **The Statute Corpus** | Exposes the 18 topic-level Hong Kong statute digests in [`_statute_corpus/`](_statute_corpus/). |
| 🛡️ | **The Compliance Officer** | Flags conduct, confidentiality, client-money, PDPO, AML/KYC, and related risk categories for practitioner review. |
| 📅 | **The Calendar Sync** | Generates ICS feeds for iPhone Calendar, Google Calendar, or Outlook. HKT is UTC+8 with no DST. |

---

## 🚀 Install in 30 minutes

### Step 1 — Pick your operating system

| OS | Guide |
|---|---|
| 🍎 **Mac** | Standard Python install in Terminal |
| 🐧 **Linux** | Same commands as Mac |
| 🪟 **Windows** | PowerShell · same install flow |

### Step 2 — Install Python once, then install the tool

```bash
pip install git+https://github.com/Wolfgangrush/ai-brain-hongkong.git
```

After installation, the command you use is:

```bash
ailawfirm-hongkong
```

### Step 3 — Connect a local AI brain

```bash
ailawfirm-hongkong connect-local
```

Local mode is the preferred privacy posture for client matters because no query is sent to a cloud-AI provider.

### Step 4 — Run

```bash
ailawfirm-hongkong reception
ailawfirm-hongkong ask "validate [2023] HKCFI 1234"
ailawfirm-hongkong ask "which court has jurisdiction over my matter"
ailawfirm-hongkong chat
ailawfirm-hongkong recap
```

Inside a host CLI opened in this folder, just say **"turn it on"**. The repository rules route substantive legal queries through the brain.

Sample prompts:

```text
> tell me about HKIAC-seated arbitration
> validate [2023] HKCFI 1234
> check this post: "Award-winning Hong Kong litigator"
> what's the limitation for a contract claim under the Limitation Ordinance?
> add hearing MAT-2026-042 HKCFI 2026-06-09 10:00 HKT
> sync calendar
```

---

## 🔒 Privacy & Data Handling — what stays where

**Architecture — three pieces decide your privacy posture:**

**(1) Local-first state.** Your matters, drafts, audit logs, calendar entries, and configuration live in `~/.ailawfirm-hongkong/`. The tool is local-first, runs in the terminal, and is built so the publisher operates no first-party cloud service for your matters.

**(2) LLM backend — you choose.** Local mode keeps prompts on your machine. Cloud mode is optional and should be a deliberate practitioner decision.

**(3) Pseudonymisation Gateway — audited pre-cloud barrier.** When cloud mode is used, the gateway pseudonymises client identifiers **BEFORE any cloud-AI call**. It covers:

- Hong Kong Identity Card numbers validated with the official mod-11 check-digit algorithm.
- Hong Kong phone numbers.
- Hong Kong neutral-citation case numbers across all 12 Practice Direction 5.5 court codes: `HKCFA`, `HKCA`, `HKCFI`, `HKDC`, `HKFC`, `HKMagC`, `HKLdT`, `HKLaT`, `HKCT`, `HKCrC`, `HKSCT`, `HKOAT`.
- Cross-jurisdiction identifiers retained for Hong Kong matters touching Singapore or India parties.

The gateway was adversarially audited against Practice Direction 5.5 and published HKID vectors. The package ships with **152 passing tests**.

**PDPO and cloud mode.** Gateway pseudonymisation is a technical privacy safeguard. It does **not** discharge your obligations under the Personal Data (Privacy) Ordinance (Cap. 486), PCPD guidance, or professional-conduct duties. The PDPO is principle-based and has **no mandatory general breach-notification regime**. You remain responsible for your data-use decision, client instructions, professional duties, and verification.

**Professional confidentiality** applies in every configuration. Gateway pseudonymisation supports your confidentiality posture in cloud mode but does not replace practitioner judgment.

The Compliance Officer flags Hong Kong conduct, privacy, client-money, AML/KYC, and related risk categories based on matter context. Treat those flags as prompts for practitioner verification, not legal advice.

---

## 📁 Where your data lives

```text
~/.ailawfirm-hongkong/                  ← Mac/Linux
C:\Users\YourName\.ailawfirm_hongkong\  ← Windows
├── palace/                             ← matter/client/citation memory
├── config.json                         ← settings
├── calendars/                          ← generated .ics feeds
└── people_map.json                     ← optional client alias system
```

Copy this folder to your chosen backup location if you want a portable backup of the local practice brain.

---

## 🔄 How to update your firm

When a new version of AI Brain — Hong Kong is published, update with one command:

```bash
ailawfirm-hongkong update
```

Under the hood this should pull from the Hong Kong repository at:

```text
https://github.com/Wolfgangrush/ai-brain-hongkong
```

After it finishes, restart any open `ailawfirm-hongkong` session so the new skills and prompts load.

### When to update

- **The publisher tells you** a new version is out.
- **Monthly hygiene** — update once a month so you stay current on skills and bug fixes.
- **After hitting a bug** — first thing to try is updating, in case it is already fixed upstream.

### What does NOT update by design

- Your matter folders.
- Your local `CLAUDE.md` customisations, where present.
- Your `~/.ailawfirm-hongkong/` config and palace data.
- Your chosen AI model setup.

Only the installed code, skills, and template files refresh. Your practice data is not replaced by an update.

---

## 🛤️ Roadmap (honest)

> 🙏 **Honest note on timelines:** Solo-author OSS. Ships as time permits. Roadmap items are indicative, not promised dates. Open an issue if a specific feature matters to your work.

- **v0.1 shipped** — SOLO terminal front desk, local-first architecture, connected brain commands, PII pseudonymisation gateway, 18 topic-level Hong Kong statute digests, English-only working layer, and v0.1 specialist skeletons.
- **Knowledge verification** — section-text verification for the statute corpus is still pending final verification against Hong Kong e-Legislation.
- **Traditional Chinese** — deferred until practitioner-reviewed bilingual coverage is available.
- **Specialists** — several specialist agents remain v0.1 skeletons whose substantive answers come from the connected LLM host and require verification.
- **Drafting layer** — Hong Kong drafting scaffolds should remain cited software scaffolds, not legal advice.

---

## 📚 Documentation

| File | What it covers |
|---|---|
| [GETTING_STARTED.md](GETTING_STARTED.md) | 30-minute tour |
| [DISCLAIMER.md](DISCLAIMER.md) | Legal disclaimer · Hong Kong professional-conduct positioning · PDPO positioning · publisher status |
| [NO_PII_NO_DATA.md](NO_PII_NO_DATA.md) | Zero-collection architecture · cloud-mode privacy analysis |
| [SECURITY.md](SECURITY.md) | Vulnerability reporting · coordinated disclosure · security hygiene |
| [MODEL_SETUP.md](MODEL_SETUP.md) | Local vs cloud setup |
| [SCOPE.md](SCOPE.md) | What's in v0.1 and what's not |
| [KNOWLEDGE_PROVENANCE.md](KNOWLEDGE_PROVENANCE.md) | Domain-claim provenance discipline |
| [_statute_corpus/INDEX.md](_statute_corpus/INDEX.md) | 18-digest Hong Kong statute corpus index |
| [_statute_corpus/_STATUTE_CORPUS_SUMMARY.md](_statute_corpus/_STATUTE_CORPUS_SUMMARY.md) | Corpus summary and currency warnings |
| [examples/drafting/README.md](examples/drafting/README.md) | Drafting scaffolds README |
| [BLOCKERS.md](BLOCKERS.md) | Known limitations and backlog |
| [AUDIT_v0.1.md](AUDIT_v0.1.md) | Pre-ship checklist run |
| [PII_SCAN_v0.1.md](PII_SCAN_v0.1.md) | PII firewall sweep record |

---

## 🙏 Credits

- **Engine — architectural credit:** [MemPalace](https://github.com/MemPalace/mempalace), MIT-licensed. Downstream fork of MemPalace 3.0.0. All architectural credit to the MemPalace Contributors.
- **Publisher:** [wolfgang_rush](https://github.com/Wolfgangrush) — an Indian advocate (High Courts of India, India). MIT-licensed legal-tech publisher.
- **Inspired by:** every Hong Kong solicitor or barrister doing serious practice work without large-firm support.

---

## ⚠️ Disclaimer

This tool helps you organize your practice. It does **NOT** give legal advice. It does **NOT** replace your professional judgment. It does **NOT** solicit work on your behalf. Hong Kong professional-conduct risk flagging is built in, but **YOU** remain responsible for compliance with all applicable solicitor or barrister conduct rules, the PDPO, AML/CTF duties, and client-money rules.

The publisher is not admitted in Hong Kong. The publisher does not offer legal services in Hong Kong. This is an open-source software publication under the MIT License for Hong Kong practitioners' own use.

Ships AS-IS without warranty. See [LICENSE](LICENSE).

---

## 📞 Support

- **Issues / bugs:** https://github.com/Wolfgangrush/ai-brain-hongkong/issues
- **Translation help:** [TRANSLATION_HELP_WANTED.md](TRANSLATION_HELP_WANTED.md) (Traditional Chinese PRs welcome)
- **Want to add a feature?** Open an issue with `[feature-request]` label

---

`Let's begin.`
