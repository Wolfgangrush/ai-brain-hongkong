# SCOPE — AI Brain · Hong Kong · Solo · v0.1

## In scope (v0.1 must-haves)

- [x] Forked from MemPalace 3.0.0 (MIT) — `_research/` preserved
- [x] Package renamed to `ailawfirm_hongkong`
- [x] pyproject.toml v0.1.0 with Hong Kong Solo metadata
- [x] README positioned for Hong Kong solicitors and barristers · MemPalace credited
- [x] SCOPE.md (this file)
- [x] KNOWLEDGE_PROVENANCE.md (every claim traces to a `_research/` file)
- [x] `core/ontology.py` — Hong Kong matter types · court hierarchy · statute registry · solicitor/barrister conduct materials
- [x] `core/calendar/` — ICS writer + publisher abstraction (ADR-002 D4)
- [x] `brain/` — 10-intent classifier (added CALENDAR_QUERY + CALENDAR_ADD) + router
- [x] `agents/` — 7 specialist agents (calendar_agent NEW)
- [x] MCP tool 1: `hongkong_court_lookup` (court stubs)
- [x] MCP tool 2: `hongkong_citation_validator` (HKCFA · HKCA · HKCFI · HKDC · HKLRD · HKC · HKCFAR)
- [x] MCP tool 3: calendar sync (write .ics + publish)
- [x] Test suite covering ontology · MCP tools · brain end-to-end · ICS validity
- [x] MCP server wired with the 3 new tools
- [x] All tests passing
- [x] Local commits clean

## Explicitly out of scope (NOT v0.1)

- [ ] Firm mode (multi-user · roles · billing) — v0.3+
- [ ] Real statute verbatim text — needs source PDFs · v0.2+
- [ ] Drafting templates — wolfgang_rush plugin family · separate repo
- [ ] Hong Kong e-Legislation / public judgments database lookup — v0.4+
- [ ] Matter calendar UI / matter dashboard — v0.2+
- [ ] Client billing module — v0.2+
- [ ] Apple EventKit native integration — v0.2 (macOS only)
- [ ] CalDAV bidirectional sync — v0.2+
- [ ] Google Calendar API direct (REJECTED — see ADR-002 D6)
- [ ] GitHub publish — post-publisher-verify
- [ ] Production deployment — post-hardening
- [ ] UI (terminal or web) beyond CLI stubs — post-v0.1
- [ ] AI generation of legal advice — Hong Kong professional-conduct firewall · forbidden permanently

## Verification path

v0.1 is verified by the publisher (wolfgang_rush) before any GitHub publish.

## Falsification

If v0.1 cannot achieve all "in scope" items in the build session, halt and report — do not pad scope to declare victory.
