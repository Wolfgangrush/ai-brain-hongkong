"""
Ontology module — AI Brain · Hong Kong · Solo · v0.1

Hong Kong legal-practice enums. All values traced to _statute_corpus/ files
per KNOWLEDGE_PROVENANCE.md. Hong Kong is a common-law jurisdiction; all
ordinances are cited by Chapter (Cap.) number under the Laws of Hong Kong.

PROVENANCE: CITED:_statute_corpus/_research/hk-statute-research-2026-07-19.md for HongKongStatute
PROVENANCE: STRUCTURAL (public court-structure facts) for HongKongCourt / MatterType
PROVENANCE: CITED:_statute_corpus/s07-legal-practitioners.md for HongKongConductRule
"""

from enum import Enum
from dataclasses import dataclass, field
from typing import Optional


class MatterType(Enum):
    """Hong Kong matter type codes — non-exhaustive v0.1 set.
    PROVENANCE: STRUCTURAL (Rules of the High Court Cap. 4A / District Court Cap. 336H)."""

    WRIT = "Writ of Summons (RHC Order 6)"
    OS = "Originating Summons"
    OM = "Originating Motion"
    DC_CIVIL = "District Court Civil Action"
    SCT_CLAIM = "Small Claims Tribunal claim"
    LABOUR_CLAIM = "Labour Tribunal claim"
    LANDS_TRIBUNAL = "Lands Tribunal matter"
    CRIM_CASE = "Criminal Case"
    MAGISTRACY_APPEAL = "Magistracy Appeal"
    CFI_APPEAL = "Court of First Instance Appeal"
    CA_APPEAL = "Court of Appeal Appeal"
    CFA_APPEAL = "Court of Final Appeal Appeal"
    JR = "Judicial Review (RHC Order 53)"
    HKIAC_ARB = "Hong Kong International Arbitration (HKIAC)"
    FAMILY_DIVORCE = "Matrimonial / Divorce Proceeding"
    PROBATE = "Probate / Administration matter"
    OTHER = "Other (specify in description)"


class HongKongCourt(Enum):
    """Hong Kong court and tribunal hierarchy.
    PROVENANCE: STRUCTURAL (Judiciary of the Hong Kong SAR)."""

    CFA = "Court of Final Appeal"
    HC_CA = "High Court — Court of Appeal"
    HC_CFI = "High Court — Court of First Instance"
    DISTRICT = "District Court"
    FAMILY = "Family Court"
    MAGISTRATES = "Magistrates' Courts"
    LANDS = "Lands Tribunal"
    LABOUR = "Labour Tribunal"
    SMALL_CLAIMS = "Small Claims Tribunal"
    CORONERS = "Coroner's Court"
    OBSCENE_ARTICLES = "Obscene Articles Tribunal"
    OTHER = "Other (specify)"


class HongKongStatute(Enum):
    """Hong Kong statute registry (Laws of Hong Kong, by Chapter) — v0.1 references.
    Digests live in _statute_corpus/. PROVENANCE: see KNOWLEDGE_PROVENANCE.md."""

    PDPO_CAP486 = "Personal Data (Privacy) Ordinance (Cap. 486)"
    SALE_OF_GOODS_CAP26 = "Sale of Goods Ordinance (Cap. 26)"
    CECO_CAP71 = "Control of Exemption Clauses Ordinance (Cap. 71)"
    MISREP_CAP284 = "Misrepresentation Ordinance (Cap. 284)"
    COMPANIES_CAP622 = "Companies Ordinance (Cap. 622)"
    CRIMES_CAP200 = "Crimes Ordinance (Cap. 200)"
    OAPO_CAP212 = "Offences against the Person Ordinance (Cap. 212)"
    THEFT_CAP210 = "Theft Ordinance (Cap. 210)"
    EVIDENCE_CAP8 = "Evidence Ordinance (Cap. 8)"
    LIMITATION_CAP347 = "Limitation Ordinance (Cap. 347)"
    LPO_CAP159 = "Legal Practitioners Ordinance (Cap. 159)"
    PROBATE_ADMIN_CAP10 = "Probate and Administration Ordinance (Cap. 10)"
    WILLS_CAP30 = "Wills Ordinance (Cap. 30)"
    MATRIMONIAL_CAUSES_CAP179 = "Matrimonial Causes Ordinance (Cap. 179)"
    MPPO_CAP192 = "Matrimonial Proceedings and Property Ordinance (Cap. 192)"
    EMPLOYMENT_CAP57 = "Employment Ordinance (Cap. 57)"
    OCCUPIERS_LIABILITY_CAP314 = "Occupiers Liability Ordinance (Cap. 314)"
    CONVEYANCING_PROPERTY_CAP219 = "Conveyancing and Property Ordinance (Cap. 219)"
    LANDLORD_TENANT_CAP7 = "Landlord and Tenant (Consolidation) Ordinance (Cap. 7)"
    WINDING_UP_CAP32 = "Companies (Winding Up and Miscellaneous Provisions) Ordinance (Cap. 32)"
    BANKRUPTCY_CAP6 = "Bankruptcy Ordinance (Cap. 6)"
    MENTAL_HEALTH_CAP136 = "Mental Health Ordinance (Cap. 136)"
    TRADE_DESCRIPTIONS_CAP362 = "Trade Descriptions Ordinance (Cap. 362)"
    UNCONSCIONABLE_CONTRACTS_CAP458 = "Unconscionable Contracts Ordinance (Cap. 458)"
    COPYRIGHT_CAP528 = "Copyright Ordinance (Cap. 528)"
    ETO_CAP553 = "Electronic Transactions Ordinance (Cap. 553)"
    ARBITRATION_CAP609 = "Arbitration Ordinance (Cap. 609)"
    # procedure (referenced, not digested at v0.1)
    HIGH_COURT_ORDINANCE_CAP4 = "High Court Ordinance (Cap. 4) + Rules of the High Court (Cap. 4A)"
    DISTRICT_COURT_ORDINANCE_CAP336 = "District Court Ordinance (Cap. 336)"
    CRIMINAL_PROCEDURE_CAP221 = "Criminal Procedure Ordinance (Cap. 221)"
    MAGISTRATES_CAP227 = "Magistrates Ordinance (Cap. 227)"


class HongKongConductRule(Enum):
    """Hong Kong professional-conduct references. Hong Kong has a SPLIT profession:
    SOLICITORS are regulated by the Law Society of Hong Kong; BARRISTERS by the
    Hong Kong Bar Association. Instruments are named accurately; where a precise
    rule/paragraph number is not established at v0.1 it is left to verification.
    PROVENANCE: CITED:_statute_corpus/s07-legal-practitioners.md (LPO Cap. 159)."""

    # Solicitors (Law Society of Hong Kong)
    SOL_GUIDE_PROF_CONDUCT = (
        "The Hong Kong Solicitors' Guide to Professional Conduct (Law Society of Hong Kong)"
    )
    SOL_PRACTICE_PROMOTION_CODE = (
        "Solicitors' Practice Promotion Code — restrictions on publicity/advertising"
    )
    SOL_NO_TOUTING = "Prohibition on touting / unfair attraction of business (solicitors)"
    SOL_ACCOUNTS_RULES = "Solicitors' Accounts Rules — client money handling (compliance gate)"
    SOL_CONFLICT = "Conflict-of-interest duty (Solicitors' Guide)"
    SOL_CONFIDENTIALITY = "Duty of confidentiality (Solicitors' Guide)"
    # Barristers (Hong Kong Bar Association)
    BAR_CODE_OF_CONDUCT = "The Code of Conduct of the Bar of Hong Kong SAR (Bar Association)"
    BAR_CAB_RANK = "Cab-rank rule (barristers)"
    # Shared / paramount
    DUTY_TO_COURT_PARAMOUNT = "Paramount duty to the Court (both branches)"
    LPO_CAP159 = (
        "Legal Practitioners Ordinance (Cap. 159) — admission & regulation of both branches"
    )


@dataclass
class Matter:
    """A single matter (case file) — v0.1 shape only.
    PROVENANCE: STUB — full lifecycle in v0.2+"""

    matter_id: str
    matter_type: MatterType
    court: HongKongCourt
    short_title: str
    parties_plaintiff: list[str] = field(default_factory=list)
    parties_defendant: list[str] = field(default_factory=list)
    statutes_invoked: list[HongKongStatute] = field(default_factory=list)
    filed_date: Optional[str] = None  # ISO YYYY-MM-DD
    next_hearing_date: Optional[str] = None  # used by calendar_agent
    next_hearing_location: Optional[str] = None
    status_note: Optional[str] = None


@dataclass
class Citation:
    """A parsed Hong Kong legal citation.
    Neutral citations: [YYYY] HKCFA / HKCA / HKCFI / HKDC / HKFC N.
    Reporters: HKLRD (HK Law Reports & Digest) · HKC (HK Cases) · HKCFAR (CFA Reports)."""

    raw: str
    format: (
        str  # 'HKCFA' | 'HKCA' | 'HKCFI' | 'HKDC' | 'HKFC' | 'HKLRD' | 'HKC' | 'HKCFAR' | 'UNKNOWN'
    )
    year: Optional[int] = None
    volume_or_court: Optional[str] = None
    page_or_serial: Optional[int] = None
    valid: bool = False
    parse_notes: Optional[str] = None


@dataclass
class CalendarEvent:
    """A calendar event written to the ICS feed by calendar_agent.
    PROVENANCE: STRUCTURAL (no domain claim) + ADR-002 D7 (alias summary discipline)."""

    event_id: str
    matter_id: Optional[str] = None
    summary_alias: str = ""  # lock-screen safe: "MAT-2026-042 | hearing | CFI Court 12"
    body_full: str = ""  # hidden until tapped: full matter detail
    start_iso: str = ""  # YYYY-MM-DDTHH:MM:SS+08:00 (HKT)
    end_iso: str = ""  # YYYY-MM-DDTHH:MM:SS+08:00
    location: Optional[str] = None
    event_type: str = "hearing"  # hearing | deadline | reminder | client_meeting
