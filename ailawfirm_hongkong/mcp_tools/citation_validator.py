"""
hongkong_citation_validator MCP tool — v0.1.

Validates and parses Hong Kong legal citations.
PROVENANCE: STRUCTURAL (citation formats supplied for Hong Kong localisation)
"""

import re
from ailawfirm_hongkong.core.ontology import Citation


_NEUTRAL_PATTERNS = {
    "HKCFA": re.compile(r"^\[(?P<year>\d{4})\]\s+HKCFA\s+(?P<serial>\d+)$"),
    "HKCA": re.compile(r"^\[(?P<year>\d{4})\]\s+HKCA\s+(?P<serial>\d+)$"),
    "HKCFI": re.compile(r"^\[(?P<year>\d{4})\]\s+HKCFI\s+(?P<serial>\d+)$"),
    "HKDC": re.compile(r"^\[(?P<year>\d{4})\]\s+HKDC\s+(?P<serial>\d+)$"),
    "HKFC": re.compile(r"^\[(?P<year>\d{4})\]\s+HKFC\s+(?P<serial>\d+)$"),
}
_REPORT_PATTERNS = {
    "HKLRD": re.compile(
        r"^\((?P<year>\d{4})\)\s+(?P<volume>\d+)\s+HKLRD\s+(?P<page>\d+)$"
    ),
    "HKC": re.compile(
        r"^\[(?P<year>\d{4})\]\s+(?P<volume>\d+)\s+HKC\s+(?P<page>\d+)$"
    ),
    "HKCFAR": re.compile(
        r"^\((?P<year>\d{4})\)\s+(?P<volume>\d+)\s+HKCFAR\s+(?P<page>\d+)$"
    ),
}


def hongkong_citation_validator(citation_string: str) -> dict:
    if not isinstance(citation_string, str):
        return _to_dict(
            Citation(
                raw=str(citation_string), format="UNKNOWN", parse_notes="input was not a string"
            )
        )

    s = citation_string.strip()

    for citation_format, pattern in _NEUTRAL_PATTERNS.items():
        m = pattern.match(s)
        if m:
            return _to_dict(
                Citation(
                    raw=s,
                    format=citation_format,
                    year=int(m.group("year")),
                    volume_or_court=citation_format,
                    page_or_serial=int(m.group("serial")),
                    valid=True,
                )
            )

    for citation_format, pattern in _REPORT_PATTERNS.items():
        m = pattern.match(s)
        if m:
            return _to_dict(
                Citation(
                    raw=s,
                    format=citation_format,
                    year=int(m.group("year")),
                    volume_or_court=m.group("volume"),
                    page_or_serial=int(m.group("page")),
                    valid=True,
                )
            )

    return _to_dict(
        Citation(raw=s, format="UNKNOWN", valid=False, parse_notes="no Hong Kong citation match")
    )


def _to_dict(c: Citation) -> dict:
    return {
        "raw": c.raw,
        "format": c.format,
        "year": c.year,
        "court_or_reporter": c.volume_or_court,
        "page_or_serial": c.page_or_serial,
        "valid": c.valid,
        "parse_notes": c.parse_notes,
    }
