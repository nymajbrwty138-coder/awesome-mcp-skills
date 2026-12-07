# Skill Template

Use this template when creating a new MCP skill.

## Checklist

- [ ] Clear single purpose
- [ ] Good README with usage examples
- [ ] Minimal and pinned dependencies
- [ ] Input validation and helpful error messages
- [ ] Works with Claude Desktop / Cursor / other MCP clients
- [ ] MIT or compatible license

## Suggested Layout

```text
skills/your-skill-name/
├── README.md
├── requirements.txt
├── server.py
└── (optional) tests/
```

## FastMCP Starter

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("your-skill-name")

@mcp.tool()
def example_tool(param: str) -> str:
    """Short description of what this tool does."""
    return f"Processed: {param}"

if __name__ == "__main__":
    mcp.run()
```
