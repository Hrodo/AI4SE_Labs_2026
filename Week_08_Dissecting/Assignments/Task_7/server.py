"""A local MCP server exposing one integer addition tool over stdio."""

from mcp.server.fastmcp import FastMCP


mcp = FastMCP("week08-task7")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
