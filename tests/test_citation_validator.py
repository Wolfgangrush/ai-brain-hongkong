"""Tests for hongkong_citation_validator MCP tool — Hong Kong v0.1."""

from aibrain_hongkong.mcp_tools.citation_validator import hongkong_citation_validator


def test_valid_hkcfa_neutral():
    r = hongkong_citation_validator("[2024] HKCFA 12")
    assert r["valid"] is True
    assert r["format"] == "HKCFA"
    assert r["year"] == 2024
    assert r["page_or_serial"] == 12


def test_valid_hkca_neutral():
    r = hongkong_citation_validator("[2024] HKCA 12")
    assert r["valid"] is True
    assert r["format"] == "HKCA"


def test_valid_hkcfi_neutral():
    r = hongkong_citation_validator("[2023] HKCFI 1234")
    assert r["valid"] is True
    assert r["format"] == "HKCFI"
    assert r["year"] == 2023
    assert r["page_or_serial"] == 1234


def test_valid_hkdc_neutral():
    r = hongkong_citation_validator("[2024] HKDC 89")
    assert r["valid"] is True
    assert r["format"] == "HKDC"


def test_valid_hkfc_neutral():
    r = hongkong_citation_validator("[2024] HKFC 9")
    assert r["valid"] is True
    assert r["format"] == "HKFC"


def test_valid_remaining_pd55_neutral_codes():
    cases = [
        ("HKMagC", "[2024] HKMagC 15", 2024, 15),
        ("HKLdT", "[2023] HKLdT 42", 2023, 42),
        ("HKLaT", "[2024] HKLaT 7", 2024, 7),
        ("HKCT", "[2023] HKCT 3", 2023, 3),
        ("HKCrC", "[2024] HKCrC 11", 2024, 11),
        ("HKSCT", "[2024] HKSCT 88", 2024, 88),
        ("HKOAT", "[2022] HKOAT 4", 2022, 4),
    ]
    for code, citation, year, serial in cases:
        r = hongkong_citation_validator(citation)
        assert r["valid"] is True
        assert r["format"] == code
        assert r["court_or_reporter"] == code
        assert r["year"] == year
        assert r["page_or_serial"] == serial


def test_valid_hklrd_report():
    r = hongkong_citation_validator("(2023) 1 HKLRD 100")
    assert r["valid"] is True
    assert r["format"] == "HKLRD"
    assert r["court_or_reporter"] == "1"
    assert r["page_or_serial"] == 100


def test_valid_hkc_report():
    r = hongkong_citation_validator("[2023] 2 HKC 567")
    assert r["valid"] is True
    assert r["format"] == "HKC"


def test_valid_hkcfar_report():
    r = hongkong_citation_validator("(2023) 3 HKCFAR 42")
    assert r["valid"] is True
    assert r["format"] == "HKCFAR"


def test_invalid_missing_brackets():
    r = hongkong_citation_validator("2023 HKCFI 1234")
    assert r["valid"] is False


def test_invalid_wrong_format():
    r = hongkong_citation_validator("[2023] HKHCF 50")
    assert r["valid"] is False
    assert r["format"] == "UNKNOWN"


def test_invalid_empty_string():
    r = hongkong_citation_validator("")
    assert r["valid"] is False


def test_invalid_non_string():
    r = hongkong_citation_validator(None)
    assert r["valid"] is False
    assert "not a string" in r["parse_notes"]


def test_invalid_garbage():
    r = hongkong_citation_validator("hello world")
    assert r["valid"] is False
