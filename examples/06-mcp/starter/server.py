"""Pinned v1 SDK adapter, stdio only."""
from typing import Literal
from typing_extensions import TypedDict
from mcp.server.fastmcp import FastMCP
from authority import quality_status

class QualityReport(TypedDict):
    project: str
    revision: str
    gate: Literal["PASS", "FAIL"]
    coverage_pct: int
    minimum_pct: int
    source: str

mcp = FastMCP("quality-lab")

@mcp.tool()
def get_quality_status(project: str, revision: str) -> QualityReport:
    """Read synthetic quality gate evidence for an exact project and revision."""
    return QualityReport(**quality_status(project, revision))

if __name__ == "__main__":
    mcp.run(transport="stdio")
