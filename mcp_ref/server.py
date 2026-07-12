from mcp_ref.server.fastmcp import FastMCP
from mcp_server.tools import web_search

mcp = FastMCP("AI Research MCP Server")


@mcp.tool()
def search(query: str) -> str:
    """
    Search the internet.
    """
    return web_search(query)


if __name__ == "__main__":
    mcp.run()