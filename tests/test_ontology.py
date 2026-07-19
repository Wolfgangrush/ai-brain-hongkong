"""Tests for ontology module — Hong Kong v0.1."""

from ailawfirm_hongkong.core.ontology import (
    MatterType,
    HongKongCourt,
    HongKongStatute,
    HongKongConductRule,
    Matter,
    CalendarEvent,
)


def test_matter_type_has_writ():
    assert MatterType.WRIT.value == "Writ of Summons (RHC Order 6)"


def test_matter_type_has_judicial_review():
    assert MatterType.JR.value == "Judicial Review (RHC Order 53)"


def test_hongkong_court_has_court_of_final_appeal():
    assert HongKongCourt.CFA.value == "Court of Final Appeal"


def test_hongkong_court_has_high_court_cfi():
    assert HongKongCourt.HC_CFI.value == "High Court — Court of First Instance"


def test_hongkong_statute_has_pdpo():
    assert HongKongStatute.PDPO_CAP486.value == "Personal Data (Privacy) Ordinance (Cap. 486)"


def test_hongkong_statute_has_lpo():
    assert HongKongStatute.LPO_CAP159.value == "Legal Practitioners Ordinance (Cap. 159)"


def test_solicitors_practice_promotion_code_present():
    assert HongKongConductRule.SOL_PRACTICE_PROMOTION_CODE.value == (
        "Solicitors' Practice Promotion Code — restrictions on publicity/advertising"
    )


def test_solicitors_accounts_rules_present():
    assert HongKongConductRule.SOL_ACCOUNTS_RULES.value == (
        "Solicitors' Accounts Rules — client money handling (compliance gate)"
    )


def test_paramount_duty_present():
    assert "paramount duty" in HongKongConductRule.DUTY_TO_COURT_PARAMOUNT.value.lower()


def test_no_duplicate_matter_type_values():
    values = [m.value for m in MatterType]
    assert len(values) == len(set(values))


def test_no_duplicate_court_values():
    values = [c.value for c in HongKongCourt]
    assert len(values) == len(set(values))


def test_no_duplicate_statute_values():
    values = [s.value for s in HongKongStatute]
    assert len(values) == len(set(values))


def test_matter_dataclass_minimal():
    m = Matter(
        matter_id="OS-2026-1234",
        matter_type=MatterType.OS,
        court=HongKongCourt.HC_CFI,
        short_title="Tan v Tan",
    )
    assert m.matter_id == "OS-2026-1234"
    assert m.next_hearing_date is None


def test_calendar_event_alias_summary():
    e = CalendarEvent(
        event_id="evt-001",
        matter_id="MAT-2026-042",
        summary_alias="MAT-2026-042 | hearing | State Courts CR-23",
        body_full="Tan v Tan · CFA arrears · contested",
        start_iso="2026-06-09T10:00:00+08:00",
        end_iso="2026-06-09T11:00:00+08:00",
        event_type="hearing",
    )
    assert "MAT-2026-042" in e.summary_alias
    assert "+08:00" in e.start_iso  # HKT timezone
