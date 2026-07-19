"""Calendar specialist wrapper for the Hong Kong brain; delegates to the legacy-named ``singapore_calendar_sync`` MCP function, whose public name is retained for compatibility while the tool manages the local-first matter ICS calendar."""

from ailawfirm_hongkong.mcp_tools.calendar_sync import singapore_calendar_sync


def handle(payload: str) -> dict:
    """Pass payload to calendar sync tool.

    v0.1: assumes payload is a structured request like 'add hearing MAT-2026-042 ...'
    or 'show this week'. v0.2+: parses natural-language richly.
    """
    result = singapore_calendar_sync(payload.strip())
    return {
        "agent": "calendar_agent",
        "status": "v0.1 — calendar sync wrapped",
        "result": result,
    }
