from mcp.server.fastmcp import FastMCP

# Create MCP Server
mcp = FastMCP("My MCP Server")

# Register Tool
@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

# Run MCP Server
if __name__ == "__main__":
    mcp.run(transport="streamable-http")
