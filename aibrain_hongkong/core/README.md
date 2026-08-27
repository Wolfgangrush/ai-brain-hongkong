# core/ — Shared Domain Logic

Used by BOTH solo and firm modes:
- `ontology.py` — MatterType · HongKongCourt · HongKongStatute · HongKongConductRule + Matter and Citation dataclasses
- `courts/` — court hierarchy + jurisdiction
- `citations/` — Hong Kong citation format parsers (HKCFA · HKCA · HKCFI · HKDC · HKFC · HKLRD · HKC · HKCFAR)
- `statutes/` — PDPA · CPC · PC · LPA · ROC etc. (v0.2+ adds real text)
- `calendar/` — ICS writer + publishers (ADR-002 D4)

Anything that depends on Hong Kong jurisdiction lives here. Anything that depends on practice size lives in solo/ or firm/.
