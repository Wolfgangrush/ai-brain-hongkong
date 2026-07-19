"""court_agent — wraps hongkong_court_lookup MCP tool.
PROVENANCE: STRUCTURAL (delegates to MCP tool which has CITED provenance)."""


def handle(payload: str) -> dict:
    from ailawfirm_hongkong.mcp_tools.court_lookup import hongkong_court_lookup

    result = hongkong_court_lookup(payload.strip())
    return {
        "agent": "court_agent",
        "status": "v0.1 — court lookup wrapped",
        "result": result,
    }
