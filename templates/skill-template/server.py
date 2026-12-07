#!/usr/bin/env python3
"""
MCP Skill Template
Replace this with your actual skill implementation.
"""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("skill-template")

@mcp.tool()
def hello(name: str = "World") -> str:
    """
    A simple example tool.
    
    Args:
        name: Name to greet
    """
    return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run()
