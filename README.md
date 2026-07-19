<div align="center">

<img src="docs/banner.png" width="820"/>

**A local-first practice brain for Hong Kong lawyers.**

Visit the live site: [wolfgangrush.github.io](https://wolfgangrush.github.io)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Local-first](https://img.shields.io/badge/local--first-yes-blue.svg)](#)
[![Built for Hong Kong lawyers](https://img.shields.io/badge/built_for-Hong_Kong_lawyers-red.svg)](#)
[![Anti-fabrication](https://img.shields.io/badge/principle-anti--fabrication-orange.svg)](#)

</div>


# AI Brain for Hong Kong Lawyers

> **Free practice OS for Hong Kong solicitors and barristers. Terminal-native. Local-first by default (Ollama + Qwen3 — nothing leaves your laptop). Cloud-LLM optional with the [Pseudonymisation Gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) sanitising PII before any prompt leaves the machine. Built by an Indian advocate, for the global solo bar.**

**For qualified legal professionals only.** Intended for Hong Kong solicitors and barristers regulated under the split legal profession, in-house counsel working on Hong Kong-law matters, foreign lawyers working only within their permitted scope, or paralegals working under their supervision. Solicitors are regulated by the Law Society of Hong Kong; barristers are regulated by the Hong Kong Bar Association. **If you are not a qualified legal professional, do not use this tool to produce client-facing legal work.** Read [DISCLAIMER.md](DISCLAIMER.md) before installation.

**Version:** 2.0.0 · **License:** MIT · **Publisher:** [wolfgang_rush](https://github.com/Wolfgangrush) — an Indian advocate (High Courts of India, India). NOT admitted in Hong Kong. This is a software publication for Hong Kong legal practitioners. · **Engine:** Built on [MemPalace](https://github.com/MemPalace/mempalace) (MIT)

## 🆕 New in v2.0 — the terminal brain now works end-to-end

Earlier the brain (classify → route → specialists) was not wired to the terminal and several agents were placeholders. **Now it is a working second brain you talk to:**

| Command | What it does |
|---|---|
| `reception` | **"turn it on"** — greets you, checks every specialist is online, loads your retrospective memory |
| `ask "<question>"` | one-shot — routes your question to the right specialist and answers |
| `chat` | interactive session — keep asking; every line is routed for you (no commands to memorise) |
| `recap` | what you did in past sessions (memory persists across runs) |

Every specialist is **AI-backed** by whatever host you launch it under (Claude · GLM · Codex — it reads your `ANTHROPIC_*` environment), grounded on a deterministic engine so answers stay anchored to it. It runs under **any** host CLI — a `UserPromptSubmit` hook + `AGENTS.md` route every query through the brain instead of the model free-answering. Free public edition — no enterprise features.


> ⚠️ **AI can make mistakes. Always verify the output.**
>
> This software generates assistive drafts and suggestions only. Every legal claim, citation, statute reference, procedural step, deadline calculation, and ground of relief must be independently verified by a qualified human practitioner before filing, advising a client, or relying on the output. The publisher accepts no liability for outputs used without verification.

> 🛡️ **Privacy primitive: PII pseudonymisation** via [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) (wolfgang_rush · MIT). This firm uses the Hong Kong jurisdiction patterns + Indian-diaspora overlay for cross-jurisdiction PII coverage. Open-source · zero runtime deps · session-scoped · in-memory only · never writes PII to disk.


> 🛡️ **Pseudonymisation coverage (v0.1.1):** The privacy gateway pseudonymises PII before any cloud-API call; any residue the scanner can't fully resolve is surfaced to you and audit-logged — you retain the final call (v0.3 honest-disclosure). Covers Hong Kong-native identifiers (HKID with check-digit validation · HK phone · HKD amounts · HKCFA/HKCA/HKCFI/HKDC case numbers) and Indian-diaspora identifiers (Aadhaar · PAN · GSTIN · IFSC · Indian phone). Generic patterns (email · names with honorifics · dates · case numbers) work cross-jurisdiction.

> **🧠 AI Brain that LEARNS.** Every session makes the next one smarter. Two built-in Claude Code skills power this: `/retrospective` saves what the firm learned at session end — every jurisdiction, statute, argument pattern, and procedural rule you touched is logged so the firm's knowledge compounds. `/wake` loads that accumulated context the next time you start, so you never begin from zero. The firm is your second brain, and it gets sharper with every case.

---

## 🌐 Choose your language

| Script | Language | Audience | Guide |
|---|---|---|---|
| English | **English** | v0.1 only · Working language | [GETTING_STARTED.md](GETTING_STARTED.md) |
| 繁體中文 | **Traditional Chinese** | Deferred Hong Kong bilingual layer | (community PR welcome) |

> **Honest note:** v0.1 is English-only. Hong Kong law is bilingual; the Traditional Chinese layer is deferred and needs practitioner review before it is presented as authoritative. See [TRANSLATION_HELP_WANTED.md](TRANSLATION_HELP_WANTED.md).

---

## 💛 Why this exists

> Hong Kong solo practitioners face a dense, split-profession operating environment:
> - **Separate professional branches** — solicitors regulated by the Law Society of Hong Kong; barristers regulated by the Hong Kong Bar Association
> - **Courts and forums** spanning the Court of Final Appeal, High Court, District Court, Magistrates' Courts, specialist tribunals, and HKIAC-seated arbitration
> - **Privacy and conduct duties** under the PDPO, PCPD guidance, solicitor conduct materials, barrister conduct materials, and client-money rules where applicable
> - **Bilingual law** — v0.1 is English-only and must be verified against Hong Kong e-Legislation

Large firms have teams to navigate this complexity. Solo solicitors and barristers do not. We built this so a Hong Kong legal practitioner can have a second brain that costs **HK$0 forever**, runs locally by default (Ollama + Qwen3), and supports professional confidentiality and PDPO-aware privacy hygiene at the architecture layer — either by absence of transmission (local mode) or by Pseudonymisation Gateway sanitisation (cloud mode, with any cross-border data-transfer obligations remaining YOUR responsibility). Honest about its limitations throughout.

---

## 🧠 What's inside — specialists who live in your terminal

| # | Specialist | What they do for you |
|---|---|---|
| 🧠 | **The Receptionist (brain)** | Listens to what you say. Figures out who you need. Calls the right specialist. You never memorize commands. |
| 📂 | **The Matter Manager** | Holds every active case file — parties, prayers, hearings, orders, draft state. Open court · context comes back instantly. |
| 📜 | **The Citation Clerk** | Parses Hong Kong citations — HKCFA · HKCA · HKCFI · HKDC · HKFC · HKLRD · HKC · HKCFAR. No more eyeballing whether `[2023] HKCFI 1234` is well-formed at 11:48 PM. |
| 🏛️ | **The Court Registrar** | Knows the Hong Kong court hierarchy: Court of Final Appeal · High Court (Court of Appeal + Court of First Instance) · District Court · Magistrates' Courts · specialist forums. Court details remain topic-level and must be verified before reliance. |
| ✍️ | **The Drafting Assistant** | Points to Hong Kong drafting scaffolds and templates where present. Each template should carry a `PROVENANCE: CITED:_research/` header; verify any procedural claim against current Hong Kong court rules and practice materials before filing. |
| 📚 | **The Statute Corpus** | 18 Hong Kong digests live in [`_statute_corpus/`](_statute_corpus/): PDPO Cap. 486 · Contract/Sale of Goods/Exemption Clauses/Misrepresentation · Companies Cap. 622 · Crimes/OAPO/Theft · Evidence Cap. 8 · Limitation Cap. 347 · Legal Practitioners Cap. 159 · Probate/Wills · Matrimonial Causes Cap. 179 and Matrimonial Proceedings and Property Cap. 192 · Employment Cap. 57 · Tort/Occupiers Liability · Property/Land · Insolvency · Mental Health · Consumer Protection · Copyright Cap. 528 · Electronic Transactions Cap. 553 · Arbitration Cap. 609. Topic-level depth for v0.1; verify against Hong Kong e-Legislation. |
| 🛡️ | **The Compliance Officer** | Flags publicity, confidentiality, client-money, PDPO, AML/KYC, and conduct-risk issues using Hong Kong solicitor and barrister conduct materials: the Hong Kong Solicitors' Guide to Professional Conduct and the Solicitors' Practice Promotion Code (Law Society), and the Code of Conduct of the Bar (Bar Association). |
| 📅 | **The Calendar Sync** | ICS feed sync to iPhone Calendar / Google Calendar / Outlook — no third-party API, no data processor. code-aliased summary line (lock-screen safe) · full matter detail in event body (hidden until tap). Timezone HKT (UTC+8, no DST). |

---

## 🚀 Install in 30 minutes

### Step 1 — Pick your operating system

| OS | Guide |
|---|---|
| 🍎 **Mac** | Standard Python install (Terminal) |
| 🐧 **Linux** | Same commands as Mac |
| 🪟 **Windows** | PowerShell · same install flow |

### Step 2 — Install Python (one-time) + the tool

```bash
pip install git+https://github.com/Wolfgangrush/ai-brain-hongkong.git
```

### Step 3 — Connect an AI brain (ONE COMMAND)

```bash
python3 -m ailawfirm_hongkong connect-local
```

This single command:
1. Detects if Ollama is installed; if not, prints platform-specific install instructions
2. Detects your laptop's RAM
3. Recommends and downloads the right Qwen3 model (14b for 16GB+ · 7b for 8GB · 1.7b for older laptops)
4. Writes config so all subsequent calls route to local Ollama
5. Runs a smoke test to confirm local connectivity

After this, **no queries leave your laptop**.

Three honest model options — see [MODEL_SETUP.md](MODEL_SETUP.md):

| Choice | Cost | Privacy | Best for |
|---|---|---|---|
| 🥇 **Local Ollama + Qwen3** | HK$0 forever | Best privacy posture — nothing leaves your laptop | **Client matters · professional-confidentiality work · PDPO-sensitive work · use this tier when zero cross-border data flow is required** |
| 🥈 **DeepSeek API** | ~HK$15-40/mo | Pseudonymisation Gateway sanitises HKID/HK case references/Aadhaar + names before transmission, but cloud processing may still create data-transfer obligations | Non-client work · public-law research · drafting templates |
| 🥉 **Claude / Gemini API** | ~HK$200-625/mo | Gateway sanitises before transmission; you still need to verify the vendor terms and your own PDPO/professional-conduct posture | Heavy daily users with documented client, confidentiality, and privacy basis for cloud use. |

### Step 4 — Run

**▶ Quickstart — the commands that now work:**
```bash
python3 -m ailawfirm_hongkong reception                 # turn it on: greeting + systems check + memory
python3 -m ailawfirm_hongkong ask "validate a case citation"
python3 -m ailawfirm_hongkong ask "which court has jurisdiction over my matter"
python3 -m ailawfirm_hongkong chat                      # interactive — type anything, it routes for you
python3 -m ailawfirm_hongkong recap                     # what you did last time
```
Inside a host CLI (Claude / GLM / Codex) opened in this folder, just say **"turn it on"** — the receptionist greets you and routes everything through the brain.


```bash
python3 -m ailawfirm_hongkong
```

Sample commands:

```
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

**(1) Local-only state.** Your matters, drafts, audit logs, calendar entries, and configuration live in `~/.ailawfirm_hongkong/`. Never uploaded by the tool. Never synced to a third-party cloud by the tool. No telemetry. No "anonymous usage statistics." The publisher operates zero infrastructure and cannot access this folder. Verifiable via `grep -ri "telemetry\|analytics\|requests.post\|urlopen" ailawfirm_hongkong/` — should return only user-initiated cloud-LLM calls.

**(2) LLM backend — you choose.** The default `connect-local` command configures Ollama + Qwen3 to run the language model on your laptop. If you opt into a cloud-LLM tier (DeepSeek / Claude / Gemini) for quality reasons, see the tier table above for cost + privacy trade-offs.

**(3) Pseudonymisation Gateway — always-on for cloud mode.** When you configure a cloud-LLM provider in `~/.ailawfirm_hongkong/config.json`, the internalised `PseudonymisationGateway` (source: `ailawfirm_hongkong/pseudonymisation.py`) automatically substitutes real names, government IDs (HKID with check-digit validation · Aadhaar for Indian-diaspora matters), contact identifiers (phone · email), and case references (HKCFA · HKCA · HKCFI · HKDC numbers) with deterministic placeholders BEFORE the prompt leaves your machine. The placeholder ↔ original map lives in memory only (never written to disk; destroyed when the gateway goes out of scope). Cloud vendors see only the abstract structure of the matter; the user sees real values restored in the response.

**PDPO and cloud mode.** Gateway sanitisation is a technical privacy safeguard, but it does NOT discharge your obligations under the Personal Data (Privacy) Ordinance (Cap. 486), PCPD guidance, or professional-conduct duties. Document the basis in your audit log before invoking cloud mode for client work.

**Professional confidentiality** applies in either configuration. Gateway sanitisation in cloud mode supports your confidentiality posture but does not displace it.

The Compliance Officer agent flags Hong Kong conduct, privacy, client-money, and AML/KYC risk categories based on matter context. Treat those flags as prompts for practitioner verification, not legal advice.

The wedge: many cloud-AI legal tools send raw client PII to the LLM by default. wolfgang_rush AI Brain — Hong Kong ships Ollama-first AND ships the Gateway as the privacy primitive that narrows the gap when you choose cloud mode for quality reasons — while remaining honest that PDPO, professional-conduct, and sectoral obligations remain yours to execute.

### What goes to the API provider during each query

Each time the firm reasons about a matter, the following are sent to your chosen API provider:
- Your prompt (the question or instruction)
- Relevant context the firm pulls from your local matter folder (current draft state, recent orders, citations being verified)

Your full matter history, audit logs, and unrelated cases are NOT sent. The firm sends the minimum context needed to answer the current question.

### What API providers contractually guarantee

| Provider | Trains on your data? | Retention | Source |
|---|---|---|---|
| **Claude API** (Anthropic) | ❌ No — Commercial Services data is not used for training | ~30 days for safety/abuse review (Zero Data Retention available on enterprise contract) | [Anthropic Privacy Policy](https://www.anthropic.com/legal/privacy) · [Commercial Terms](https://www.anthropic.com/legal/commercial-terms) |
| **OpenAI API** (GPT-4) | ❌ No — API data not used for training since March 2023 | ~30 days for abuse review (ZDR available) | [OpenAI API Data Usage Policies](https://openai.com/policies/api-data-usage-policies) |
| **Gemini API (paid via Vertex AI)** | ❌ No — paid-tier API data not used for training | Per Google Cloud contract | [Vertex AI data governance](https://cloud.google.com/vertex-ai/docs/general/data-governance) |
| **Gemini Free Tier** | ⚠️ **YES — Google AI uses free-tier prompts to improve products** | — | [Google AI Studio terms](https://ai.google.dev/gemini-api/terms) — **DO NOT use free-tier Gemini for confidential client matters.** |
| **DeepSeek V4 Pro API** | ❌ No — per DeepSeek API terms, inputs/outputs not used for model training | Retention policy less documented than OpenAI/Anthropic; verify for matter sensitivity | [DeepSeek API ToS](https://platform.deepseek.com/api-docs/legal) · **Note:** provider is China-based; consider jurisdictional data-residency requirements |

### What that does NOT mean — solicitor's residual risk

Even though API data is not used for training:

1. **Data IS in transit** during each query — it passes through the provider's infrastructure
2. **Brief logging retention** (typically 30 days) means the provider holds the data for that window
3. **Lawful access requests** — a subpoena, lawful intercept warrant, PDPO data-access request, or provider security incident could expose data during the retention window
4. **Provider-side breach risk** — however small, it exists

This is fundamentally different from local-LLM mode (where no data leaves your machine, ever, period). The `connect-local` command already configures Ollama + Qwen3 as the v0.1 default — solicitors handling confidential, privileged, or special-category data should stay in local-LLM mode for that work. The cloud-LLM tier exists for non-confidential research, public-law analysis, and template scaffolding where contractual no-training is a sufficient safeguard.

### Solicitor's decision

If your matter is:
- **General commercial / corporate / contract drafting** → Claude / OpenAI / paid Gemini API are appropriate. Contractual no-training protections are strong. Audit logs are local.
- **Legal-privileged client communication / privileged litigation strategy** → Evaluate against Hong Kong solicitor or barrister conduct rules and client instructions. Document the choice in your audit log.
- **PDPO-sensitive data / health / criminal record / political opinion** → Stay in `connect-local` (Ollama + Qwen3) mode. Do not opt into any cloud-LLM tier for these matters; do not use free-tier Gemini.
- **State secrets / classified material / under-seal court orders** → Stay in `connect-local` (Ollama + Qwen3) mode. For physically air-gapped networks where the pip-install / model-download / auto-update paths are also prohibited, await the v0.3+ signed offline-install bundle below.

The firm's audit log captures every API call (timestamp, agent, prompt-summary, output-summary) at `~/.ailawfirm_hongkong/audit_logs/`. Logs never leave your machine. They are your professional-conduct compliance trail.

### v0.3+ roadmap

> What v0.1 already ships: (a) local-LLM default via `connect-local` (Ollama + Qwen3 — nothing leaves your laptop in local mode), (b) configurable cloud-LLM tier covering Claude / OpenAI / paid Gemini / DeepSeek, (c) Pseudonymisation Gateway sanitising PII before any cloud-LLM call, and (d) no first-party telemetry. The items below extend the floor — they are not a future replacement for what is already shipped.

- **Signed offline-install bundle** — the `pip install` path currently touches PyPI and the Ollama model registry; v0.3+ ships a signed offline-installable archive with the Qwen3 model pre-bundled, removing the last network-touch point even at install time. For solicitors on physically air-gapped networks (under-seal court matter rooms, state-secret-clearance environments).
- **In-firm LLM tenant adapter** — drop-in config for Azure OpenAI / private Vertex / on-prem vLLM endpoints. Distinct from the today-shipped public-API cloud-LLM tier; targets solicitors whose firm already provisions LLM infrastructure under its own DPA.
- **Expanded local-model surface** — Llama 3.3 70B / Qwen 2.5 72B / DeepSeek V4 Pro (open-weights via Ollama), for solicitors with larger laptops who want better-than-Qwen3-14b local reasoning.

Tracked at: [drafting-agents-core issues](https://github.com/Wolfgangrush/drafting-agents-core/issues).

---

## Recent fixes

- Unified the ChromaDB collection name across the MCP server and the CLI / search paths — drawers filed via MCP are now findable from the CLI, and vice-versa (the canonical name lives in `BrainConfig().collection_name`).
- Removed dead code: `KnowledgeGraph.seed_from_entity_facts` (referenced a non-existent `fact_checker.py` and was never called) and a no-op `signal_categories - {"pronoun"}` line in `entity_detector.py`.
- Consolidated two duplicate stop-word sets (`entity_detector.STOPWORDS` and `dialect._STOP_WORDS`) into a single shared module (`ailawfirm_hongkong/stopwords.py`) imported by both; `mcp_server.py` now logs a warning on metadata-aggregation failures instead of swallowing them.

---

**No agenda · no telemetry · no cloud-default · MIT licensed · HK$0 forever.**

**Hong Kong professional-conduct awareness is built into the tool's audit + transparency-gate architecture.** The solicitor or barrister remains professionally responsible for every output. The firm is a force-multiplier, not a substitute for judgment.

---

## 📁 Where your data lives

```
~/.ailawfirm_hongkong/              ← Mac/Linux
C:\Users\YourName\.ailawfirm_hongkong\  ← Windows
├── palace/                          ← all matter/client/citation memory (ChromaDB)
├── config.json                      ← your settings (AI provider · timezone · prefs)
├── calendars/                       ← generated .ics feeds for iPhone/Outlook subscribe
└── people_map.json                  ← optional client alias system (lock-screen safety)
```

Copy this folder to a USB drive · OneDrive · iCloud Drive · Dropbox = complete backup of your practice in 5 seconds.

---

## 🔄 How to update your firm

When a new version of AI Brain — Hong Kong is published, you pull it in with **one command**. Your matter data + your project-root `CLAUDE.md` are **never touched** — only the firm's installed code, skills, and prompts refresh.

### Path 1 — Plain terminal

```
python3 -m ailawfirm_hongkong update
```

Under the hood this should run an upgrade from the Hong Kong repository. After it finishes, restart any open `ailawfirm_hongkong` session so the new skills + prompts load.

### Path 2 — Inside Claude Code

Type:

```
/update
```

Claude runs the same command for you and reports the result.

### Path 3 — Inside Gemini CLI

Type:

```
/update
```

Same outcome — Gemini calls `python3 -m ailawfirm_hongkong update` for you.

### When to update

- **The publisher tells you** a new version is out → update.
- **Monthly hygiene** → update once a month so you stay current on skills + bug fixes.
- **After hitting a bug** → first thing to try is updating, in case it is already fixed upstream.

### What does NOT update (by design)

- Your matter folders (`~/Desktop/<your-firm>/<matter>/...`)
- Your project-root `CLAUDE.md` (your customisations always win)
- Your `~/.ailawfirm_hongkong/` config + palace data
- Your chosen AI model setup (Ollama · DeepSeek · Claude · Gemini)

Only the firm's installed Python code, skills, and template files refresh. Your practice is unaffected.

### One catch — existing users + new template rules

If a new version updates the template `CLAUDE.md` (the firm's standing rules), your project-root `CLAUDE.md` is preserved because your customisations always win. To see what changed in the template after an update:

```
diff CLAUDE.md "$(python3 -c 'import ailawfirm_hongkong, os; print(os.path.join(os.path.dirname(ailawfirm_hongkong.__file__), "templates/CLAUDE.md"))')"
```

Review the diff and merge what you want into your own `CLAUDE.md`.

---

## 🛤️ Roadmap (honest)

> 🙏 **Honest note on timelines:** Solo-author OSS · ships as time permits · v0.2 / v0.3 / v0.4+ targets are indicative, not committed dates. Open an issue if a specific feature on a specific timeline matters to your work.



- **v0.1.0** *(shipped)* — bootstrap: architecture, brain layer with 10-intent classifier, 7 specialist agents, working MCP tools (court · citation · calendar), connect-local one-command CLI, **18 Hong Kong statute digests** in `_statute_corpus/` (topic-level), Legal Practitioners Ordinance / PDPO / Hong Kong citation coverage, Pseudonymisation Gateway privacy primitive wired in, and documented PII-sweep discipline.
- **v0.2 — knowledge layer** — drafting templates and deeper Hong Kong practice materials are maintained as cited software scaffolds, not legal advice. Verify any procedural step against current Hong Kong court rules, practice directions, and Hong Kong e-Legislation.
- **v0.3** *(following milestone)* — **firm mode** for multi-practitioner practices · role/permission · matter assignment · conflict-check · solicitor client-account ledger support where applicable.
- **v0.4+** — Hong Kong e-Legislation / Open Judgments cross-reference · Apple EventKit native integration · CalDAV bidirectional sync · property-conveyancing templates · trusts + estate planning · tax-controversy templates · sectoral specialisms.

Sister jurisdictions on the same architecture include India · UK · Australia · Dubai-DIFC · EU · USA · Singapore — each as its own MIT-licensed repo.

---

## 🌐 Family Status (honest · cross-firm)

The wolfgang_rush AI Brain family ships across multiple jurisdictions. Honest status of the legal-knowledge layer (statute corpus + drafting data) per firm:

| Firm | Statute corpus | Drafting corpus | Shared agents | GitHub |
|------|---|---|---|---|
| 🇮🇳 **India** | Native knowledge base · maintainer-curated | wolfgang_rush plugins (14 Indian-litigation plugins · separate stack) | Not applicable — Indian-specific | ✅ LIVE |
| 🇪🇺 **EU** | ✅ 11 statutes · 8/8 Tier-1 | ✅ **56 templates** · litigation + commercial complete (v0.2 closed 2026-05-28) | ✅ Migrated | ✅ LIVE |
| 🇦🇺 **Australia** | ✅ 13 Tier-1 statute digests + 39 research files | ✅ **79 templates** · litigation + commercial + tribunal complete (v0.2 closed 2026-05-28) | ✅ Migrated | ✅ LIVE |
| 🇦🇪 **Dubai-DIFC** | ✅ 24 statute digests · dual-track (15 DIFC + 9 Mainland UAE Federal) · v0.2 closed 2026-05-29 | ✅ **81 templates** · dual-track DIFC + Mainland · litigation + commercial + tribunal complete (v0.2 closed 2026-05-28) | ✅ Migrated | ✅ LIVE |
| **Singapore** | ✅ 17 statute digests Tier-1 | ✅ **55 templates + 6 scaffolds** · litigation + commercial + regulatory complete (v0.2 closed 2026-05-28) | ✅ Migrated | ✅ LIVE |
| **Hong Kong** | ✅ 18 statute digests Tier-1 | Topic-level Hong Kong scaffolds and templates under review | ✅ Migrated | ✅ LIVE |
| 🇬🇧 **UK** | ✅ 10 statute digests Tier-1 | ✅ **107 templates** · litigation + commercial + Tier-3 specialist + procedural anchors complete (v0.2 closed 2026-05-28) | ✅ Migrated | ✅ LIVE |
| 🇺🇸 **USA** | ✅ 23 federal-first Tier-1 statute digests | ✅ **89 templates** · all 13 litigation categories + commercial + corporate complete (v0.2 closed 2026-05-29) | ✅ Migrated | ✅ LIVE |

**Plus:**
- **AI Startup Firm — India v0.1** (legal-ops brain for founders)
- **GC In-House Brain** (multi-jurisdictional, 8 modules — 3 live · 5 shipping v0.2+)

Both share the same `drafting-agents-core` architecture pattern.

All firms migrated to the central [drafting-agents-core](https://github.com/Wolfgangrush/drafting-agents-core) agent library on 2026-05-20 (Path B-Lite) — single source of truth for the agent layer; jurisdictional knowledge stays per-firm.

---

## 📚 Documentation

| File | What it covers |
|---|---|
| [GETTING_STARTED.md](GETTING_STARTED.md) | Layman-friendly 30-minute tour |
| [DISCLAIMER.md](DISCLAIMER.md) | Full legal disclaimer · Hong Kong professional-conduct positioning · PDPO data-user analysis · UPL exclusion |
| [NO_PII_NO_DATA.md](NO_PII_NO_DATA.md) | Zero-collection architecture · PDPO and cloud-mode data-transfer analysis |
| [SECURITY.md](SECURITY.md) | Vulnerability reporting · coordinated disclosure · security hygiene |
| [MODEL_SETUP.md](MODEL_SETUP.md) | Honest privacy table · local vs cloud · third-party CLI tool warning |
| [SCOPE.md](SCOPE.md) | What's in v0.1, what's not, falsification rules |
| [KNOWLEDGE_PROVENANCE.md](KNOWLEDGE_PROVENANCE.md) | Every domain claim's source (CITED:<research-file>) |
| [_statute_corpus/INDEX.md](_statute_corpus/INDEX.md) | Statute corpus index — 18 Hong Kong digests + coverage map + v0.2 backlog |
| [_statute_corpus/_STATUTE_CORPUS_SUMMARY.md](_statute_corpus/_STATUTE_CORPUS_SUMMARY.md) | Corpus summary — authoritative sources used · currency warnings · gaps |
| [examples/drafting/README.md](examples/drafting/README.md) | Drafting scaffolds README + discipline notes |
| [BLOCKERS.md](BLOCKERS.md) | Known limitations + v0.2 backlog (8 tracked items) |
| [AUDIT_v0.1.md](AUDIT_v0.1.md) | LEGAL_EXPOSURE_PLAYBOOK §4 Pre-Ship Checklist run |
| [PII_SCAN_v0.1.md](PII_SCAN_v0.1.md) | PII firewall sweep record |

---

## 🙏 Credits

- **Engine — all architectural credit:** [MemPalace](https://github.com/MemPalace/mempalace) — the highest-scoring open-source AI memory system ever benchmarked (96.6% LongMemEval R@5), MIT-licensed. Downstream fork of MemPalace 3.0.0. All architectural credit to the MemPalace Contributors.
- **Publisher:** [wolfgang_rush](https://github.com/Wolfgangrush) — an Indian advocate (High Courts of India, India). MIT-licensed legal-tech publisher.
- **Inspired by:** every Hong Kong solicitor or barrister doing serious practice work without large-firm support.

---

## ⚠️ Disclaimer

This tool helps you organize your practice. It does **NOT** give legal advice. It does **NOT** replace your professional judgment. It does **NOT** solicit work on your behalf. Hong Kong professional-conduct risk flagging is built in but **YOU** remain responsible for compliance with all applicable solicitor or barrister conduct rules, the PDPO, AML/CTF duties, and client-money rules.

The publisher is not admitted in Hong Kong. The publisher does not offer legal services in Hong Kong. This is a software publication under the MIT License.

Ships AS-IS without warranty. See [LICENSE](LICENSE).

---

## 📞 Support

- **Issues / bugs:** https://github.com/Wolfgangrush/ai-brain-hongkong/issues
- **Translation help:** [TRANSLATION_HELP_WANTED.md](TRANSLATION_HELP_WANTED.md) (Traditional Chinese PRs welcome)
- **Want to add a feature?** Open an issue with `[feature-request]` label

---

`Let's begin.`
