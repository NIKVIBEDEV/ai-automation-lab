"""Local stdio MCP v1 demo. Read-only synthetic knowledge tools."""
from mcp.server.fastmcp import FastMCP
from knowledge import retrieve
from triage import validate_triage

mcp = FastMCP("Engineering Lab")

@mcp.tool()
def search_reference(query: str) -> list[dict]:
    """Search the small synthetic reference collection."""
    return retrieve(query)

@mcp.tool()
def validate_suggestion(raw: str) -> dict:
    """Validate a proposed JSON routing suggestion; always require human review."""
    return validate_triage(raw)

if __name__ == "__main__":
    mcp.run(transport="stdio")
