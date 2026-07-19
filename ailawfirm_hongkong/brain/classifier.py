"""Rule-based intent classifier for the Hong Kong brain; turns a front-desk query into one of the router's known intents before the request is passed to a specialist wrapper and optional memory/LLM enrichment."""

from ailawfirm_hongkong.brain.intents import Intent

_RULES: list[tuple[list[str], Intent]] = [
    (
        ["calendar", "schedule", "diary", "next week", "show today", "what's on", "agenda"],
        Intent.CALENDAR_QUERY,
    ),
    (
        ["add to calendar", "schedule for", "remind me", "set reminder", "block out"],
        Intent.CALENDAR_ADD,
    ),
    (
        [
            "citation",
            "hkcfa",
            "hkca",
            "hkcfi",
            "hkdc",
            "hkfc",
            "hklrd",
            "hkc",
            "hkcfar",
            "cite",
            "cited",
        ],
        Intent.CITATION_LOOKUP,
    ),
    (
        [
            "court",
            "jurisdiction",
            "court of final appeal",
            "high court",
            "district court",
            "family court",
            "magistrates",
            "lands tribunal",
            "labour tribunal",
            "small claims tribunal",
            "coroner",
        ],
        Intent.COURT_QUERY,
    ),
    (
        ["draft", "drafting", "originating", "affidavit", "submissions", "pleadings"],
        Intent.DRAFTING_NEED,
    ),
    (
        ["deadline", "limitation", "time bar", "directions", "case management", "sapt"],
        Intent.DEADLINE_CHECK,
    ),
    (
        [
            "practice promotion",
            "publicity",
            "solicit",
            "touting",
            "personal data",
            "data breach",
            "ethics",
            "aml",
            "kyc",
            "accounts rules",
        ],
        Intent.COMPLIANCE_FLAG,
    ),
    (["client", "client said", "client called", "client wants"], Intent.CLIENT_COMM),
    (["matter", "hearing", "order received", "argued", "filed"], Intent.MATTER_UPDATE),
]


def classify(text: str) -> Intent:
    if not isinstance(text, str) or not text.strip():
        return Intent.UNKNOWN
    t = text.lower()
    for keywords, intent in _RULES:
        if any(kw in t for kw in keywords):
            return intent
    return Intent.UNKNOWN
