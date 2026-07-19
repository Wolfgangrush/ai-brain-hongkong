"""Opus-owned acceptance test for the HKID validator (P3, ai-brain-hongkong).

Independent reference implementation of the official Hong Kong Identity Card
check-digit algorithm. If codex's `hkid_validate` mis-transcribes the algorithm,
these assertions fail. The algorithm is fixed/official; independence is in the
separate code path + hand-verified anchor ("A123456(3)" is a known-valid form).
"""
import re
import pytest

from ailawfirm_hongkong._pii_validators import hkid_validate


def _ref_check_char(body: str) -> str:
    """Independent reference: given letters+6 digits (no check char), return the
    correct HKID check character ('0'-'9' or 'A')."""
    body = body.upper()
    letters = "".join(c for c in body if c.isalpha())
    digits = "".join(c for c in body if c.isdigit())
    assert 1 <= len(letters) <= 2 and len(digits) == 6
    padded = letters.rjust(2)  # 1-letter -> leading space
    syms = [36 if c == " " else ord(c) - 55 for c in padded] + [int(d) for d in digits]
    weights = [9, 8, 7, 6, 5, 4, 3, 2]
    total = sum(v * w for v, w in zip(syms, weights))
    chk = (11 - total % 11) % 11
    return "A" if chk == 10 else str(chk)


def _valid_hkid(body: str) -> str:
    return f"{body}({_ref_check_char(body)})"


# bodies covering 1-letter and 2-letter forms
BODIES = ["A123456", "Z999999", "C654321", "AB987654", "XY123456", "WZ000001"]


@pytest.mark.parametrize("body", BODIES)
def test_valid_hkid_accepted(body):
    hkid = _valid_hkid(body)
    assert hkid_validate(hkid) is True, f"should accept valid {hkid}"


@pytest.mark.parametrize("body", BODIES)
def test_wrong_check_digit_rejected(body):
    correct = _ref_check_char(body)
    wrong = "A" if correct != "A" else "0"
    assert hkid_validate(f"{body}({wrong})") is False, f"should reject bad-check {body}({wrong})"


def test_anchor_known_valid():
    # hand-computed: A123456 -> total 481, 481 % 11 = 8, check = 3
    assert hkid_validate("A123456(3)") is True


def test_structural_junk_rejected():
    for junk in ["", "123456(3)", "A12345(3)", "ABC123456(1)", "A1234567(3)", "not-an-id"]:
        assert hkid_validate(junk) is False, f"should reject junk {junk!r}"


def test_accepts_no_parens_and_spaces():
    body = "A123456"
    c = _ref_check_char(body)
    assert hkid_validate(f"{body}{c}") is True       # no parentheses
    assert hkid_validate(f"  {body}({c})  ") is True  # surrounding whitespace
