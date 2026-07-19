"""
hongkong_court_lookup MCP tool — v0.1.

Resolves court name (fuzzy) to structured Hong Kong court info.
PROVENANCE: STRUCTURAL (public court-structure facts supplied for Hong Kong localisation)
"""

from typing import Optional
from ailawfirm_hongkong.core.ontology import HongKongCourt


_COURT_INFO: dict[HongKongCourt, dict] = {
    HongKongCourt.CFA: {
        "name": HongKongCourt.CFA.value,
        "jurisdiction_class": "Court of Final Appeal: the highest appellate court; final adjudication of civil and criminal appeals.",
    },
    HongKongCourt.HC_CA: {
        "name": HongKongCourt.HC_CA.value,
        "jurisdiction_class": "High Court, Court of Appeal: hears civil and criminal appeals from the Court of First Instance and the District Court.",
    },
    HongKongCourt.HC_CFI: {
        "name": HongKongCourt.HC_CFI.value,
        "jurisdiction_class": "High Court, Court of First Instance: unlimited original civil and criminal jurisdiction; judicial review (RHC Order 53).",
    },
    HongKongCourt.DISTRICT: {
        "name": HongKongCourt.DISTRICT.value,
        "jurisdiction_class": "District Court: limited civil jurisdiction (statutory monetary limit) and criminal jurisdiction (limited sentencing).",
    },
    HongKongCourt.FAMILY: {
        "name": HongKongCourt.FAMILY.value,
        "jurisdiction_class": "Family Court: matrimonial and family proceedings (operates within the District Court).",
    },
    HongKongCourt.MAGISTRATES: {
        "name": HongKongCourt.MAGISTRATES.value,
        "jurisdiction_class": "Magistrates' Courts: summary criminal jurisdiction.",
    },
    HongKongCourt.LANDS: {
        "name": HongKongCourt.LANDS.value,
        "jurisdiction_class": "Lands Tribunal: land, tenancy, building-management and rating/valuation disputes.",
    },
    HongKongCourt.LABOUR: {
        "name": HongKongCourt.LABOUR.value,
        "jurisdiction_class": "Labour Tribunal: employment claims; quick, informal, legal representation not allowed.",
    },
    HongKongCourt.SMALL_CLAIMS: {
        "name": HongKongCourt.SMALL_CLAIMS.value,
        "jurisdiction_class": "Small Claims Tribunal: minor monetary claims; informal, legal representation not allowed.",
    },
    HongKongCourt.CORONERS: {
        "name": HongKongCourt.CORONERS.value,
        "jurisdiction_class": "Coroner's Court: inquests into reportable deaths.",
    },
}


def _fuzzy_match(query: str) -> Optional[HongKongCourt]:
    q = query.lower().strip()
    if not q:
        return None
    for court in HongKongCourt:
        if q in court.value.lower():
            return court
    return None


def hongkong_court_lookup(court_name: str) -> dict:
    if not isinstance(court_name, str):
        return {"found": False, "error": "court_name must be a string"}
    matched = _fuzzy_match(court_name)
    if matched is None or matched not in _COURT_INFO:
        return {"found": False, "query": court_name}
    info = dict(_COURT_INFO[matched])
    info["matched_enum"] = matched.name
    info["found"] = True
    return info
