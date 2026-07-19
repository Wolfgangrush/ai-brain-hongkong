"""Tests for hongkong_court_lookup MCP tool — Hong Kong v0.1."""

from ailawfirm_hongkong.mcp_tools.court_lookup import hongkong_court_lookup


def test_lookup_court_of_final_appeal_exact():
    r = hongkong_court_lookup("Court of Final Appeal")
    assert r["found"] is True
    assert r["matched_enum"] == "CFA"
    assert (
        r["jurisdiction_class"]
        == "Court of Final Appeal: the highest appellate court; final adjudication of civil and criminal appeals."
    )


def test_lookup_high_court_court_of_appeal_exact():
    r = hongkong_court_lookup("High Court — Court of Appeal")
    assert r["found"] is True
    assert r["matched_enum"] == "HC_CA"


def test_lookup_high_court_cfi_exact():
    r = hongkong_court_lookup("High Court — Court of First Instance")
    assert r["found"] is True
    assert r["matched_enum"] == "HC_CFI"
    assert "RHC Order 53" in r["jurisdiction_class"]


def test_lookup_district_court():
    r = hongkong_court_lookup("District Court")
    assert r["found"] is True
    assert r["matched_enum"] == "DISTRICT"
    assert "limited civil jurisdiction" in r["jurisdiction_class"]


def test_lookup_labour_tribunal():
    r = hongkong_court_lookup("Labour Tribunal")
    assert r["found"] is True
    assert r["matched_enum"] == "LABOUR"
    assert "legal representation not allowed" in r["jurisdiction_class"]


def test_lookup_not_found():
    r = hongkong_court_lookup("Martian Court of Justice")
    assert r["found"] is False


def test_lookup_non_string_input():
    r = hongkong_court_lookup(42)
    assert r["found"] is False
    assert "error" in r
