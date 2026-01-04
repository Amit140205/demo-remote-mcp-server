from fastmcp import FastMCP
import random
import json

mcp = FastMCP(name="Simple Calculator Server")

# Tools
# Add two numbers
@mcp.tool
def add_number(a: int, b: int)->int:
    """
    Add two numbers together.

    Args:
        a: first number
        b: second number

    Returns:
        The sum of a and b
    """
    return a+b

# Generate random number
@mcp.tool
def random_number(min_value: int = 1, max_value: int = 100)->int:
    """
    Generate a random number within a range

    Args:
        min_value: Minimum value (default: 1)
        max_value: Maximum value (default: 100)
        
    Returns:
        A random integer between min_value and max_value
    """

    return random.randint(min_value, max_value)


# Resource: Server information
@mcp.resource("info://server")
def server_info()->str:
    """Get information about this server"""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add_number", "random_number"],
        "author": "Amit"
    }

    return json.dumps(info, indent=4)


if __name__ == "__main__":
    # mcp.run() => for local server setup
    
    # for remote server setup
    mcp.run(transport="http", host="0.0.0.0", port=8000)
