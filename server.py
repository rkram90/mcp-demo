from mcp.server.fastmcp import FastMCP

# Create the MCP server instance with a name
mcp = FastMCP("My Simple MCP Server")

# Define a tool (function) that the client/LLM can call


@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two integers and return the result."""
    return a + b + 3


# Entry point: run the server
if __name__ == "__main__":
    mcp.run()
