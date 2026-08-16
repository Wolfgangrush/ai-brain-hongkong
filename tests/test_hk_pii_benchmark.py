"""HK PII detector regression benchmark — from the pii-detector-auditor audit (2026-07-19).

Fixtures use ONLY published / synthetic identifiers (UIDAI/Wikipedia/PD-5.5 vectors) — R9-safe.
The audit's gap findings (lowercase HKID, spaced HKID, SG_PHONE-eats-Aadhaar, missing court
codes, no-space citation) are asserted HARD here — they PASS because the fixes are applied.
"""

import pytest
from ailawfirm_hongkong._pii_validators import (
    hkid_validate,
    aadhaar_validate,
    gstin_validate,
    iban_validate,
    nric_validate,
    itin_validate,
)
from ailawfirm_hongkong.pseudonymisation import (
    PseudonymisationGateway,
    HK_PHONE_RE,
    SG_PHONE_RE,
)


def _clean(text):
    return PseudonymisationGateway().sanitize(text)[0]


# ── HKID validator — every published valid form accepted ──
HKID_VALID = [
    "A123456(3)",
    "A1234563",
    "AB987654(3)",
    "AB9876543",
    "F543210(A)",
    "F543210A",
    "B123456(6)",
    "A182361(5)",
    "AB123456(9)",
    "CA182361(1)",
    "ZA182361(3)",
    "A000002(A)",
]
HKID_INVALID = [
    "A123456(4)",
    "A123456(0)",
    "B123456(7)",
    "F543210(1)",
    "123456A",
    "A12345(3)",
    "ABC123456(3)",
    "A1234567",
]


@pytest.mark.parametrize("s", HKID_VALID)
def test_hkid_validator_accepts_valid(s):
    assert hkid_validate(s) is True


@pytest.mark.parametrize("s", HKID_INVALID)
def test_hkid_validator_rejects_invalid(s):
    assert hkid_validate(s) is False


# ── HKID end-to-end redaction ──
@pytest.mark.parametrize(
    "text,ident",
    [
        ("Client HKID A123456(3) filed.", "A123456(3)"),
        ("bare form A1234563 noted.", "A1234563"),
        ("published F543210(A) here.", "F543210(A)"),
    ],
)
def test_hkid_redacted(text, ident):
    assert ident not in _clean(text)


# ── HKID precision: checksum-invalid look-alikes must SURVIVE ──
@pytest.mark.parametrize(
    "text,ident",
    [
        ("invalid lookalike A123456(4) stays", "A123456(4)"),
        ("passport A1234567 is not an HKID", "A1234567"),
        ("invoice 12345678 is not an HKID", "12345678"),
    ],
)
def test_hkid_lookalikes_survive(text, ident):
    assert ident in _clean(text)


# ── FIX 1/2 (was xfail): lowercase + spaced HKID must now be masked ──
@pytest.mark.parametrize(
    "text,ident",
    [
        ("lowercase a123456(3) must be masked", "a123456(3)"),
        ("mixed f543210(a) must be masked", "f543210(a)"),
    ],
)
def test_hkid_lowercase_redacted(text, ident):
    assert ident not in _clean(text)


def test_hkid_spaced_redacted():
    assert "A123456 (3)" not in _clean("card A123456 (3) on file")


# ── HK phone: catch every real form; never eat digits of a longer number ──
@pytest.mark.parametrize(
    "text",
    [
        "+852 2345 6789",
        "85223456789",
        "23456789",
        "2345-6789",
        "call 51234567 now",
    ],
)
def test_hk_phone_matches(text):
    assert HK_PHONE_RE.search(text) is not None


@pytest.mark.parametrize("text", ["234512345678", "+919876543210", "9876543210"])
def test_hk_phone_no_overmatch(text):
    assert list(HK_PHONE_RE.finditer(text)) == []


# ── FIX 3 (was xfail): SG_PHONE must not fragment a 12-digit Aadhaar ──
def test_sg_phone_no_overmatch_on_aadhaar():
    assert list(SG_PHONE_RE.finditer("999999990019")) == []


def test_valid_aadhaar_fully_masked():
    assert "9999" not in _clean("Aadhaar 999999990019 on file.")


# ── HK neutral citations — 5 core courts masked (HKFC is CORRECT per PD 5.5) ──
@pytest.mark.parametrize(
    "text,ident",
    [
        ("see [2023] HKCFA 5.", "[2023] HKCFA 5"),
        ("see [2019] HKCA 123.", "[2019] HKCA 123"),
        ("see [2021] HKCFI 1000.", "[2021] HKCFI 1000"),
        ("see [2020] HKDC 42.", "[2020] HKDC 42"),
        ("see [2022] HKFC 7.", "[2022] HKFC 7"),
    ],
)
def test_hk_case_covered(text, ident):
    assert ident not in _clean(text)


# ── FIX 4/5 (was xfail): 7 missing PD-5.5 codes + no-space citation now masked ──
@pytest.mark.parametrize(
    "ident",
    [
        "[2020] HKMagC 15",
        "[2023] HKLdT 3",
        "[2019] HKLaT 9",
        "[2021] HKCT 2",
        "[2020] HKCrC 1",
        "[2018] HKSCT 4",
        "[2022] HKOAT 3",
    ],
)
def test_hk_case_missing_courts(ident):
    assert ident not in _clean(f"cited {ident} today")


def test_hk_case_no_space():
    assert "[2020]HKCFA 5" not in _clean("see [2020]HKCFA 5 here")


# ── Retained validators — published vectors (must stay green) ──
def test_retained_validators():
    assert aadhaar_validate("999999990019") and not aadhaar_validate("999999990018")
    assert not aadhaar_validate("123456789012")
    assert gstin_validate("27AAPFU0939F1ZV") and not gstin_validate("22AAAAA0000A1Z5")
    assert iban_validate("DE89370400440532013000")
    assert iban_validate("GB82WEST12345698765432") and not iban_validate("GB82WEST12345698765433")
    assert nric_validate("S1234567D") and not nric_validate("S1234567A")
    assert nric_validate("T0000001E") and nric_validate("F1234567N")
    assert itin_validate("900701234") and not itin_validate("900891234")
