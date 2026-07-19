"""citation_agent — wraps hongkong_citation_validator MCP tool.
PROVENANCE: STRUCTURAL (delegates to MCP tool which has CITED provenance)."""


def handle(payload: str) -> dict:
    from ailawfirm_hongkong.mcp_tools.citation_validator import hongkong_citation_validator

    result = hongkong_citation_validator(payload.strip())
    return {
        "agent": "citation_agent",
        "status": "v0.1 — citation validator wrapped",
        "result": result,
    }
