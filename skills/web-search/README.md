# Web Search Skill (Planned / Template)

A clean MCP skill for performing web searches and returning structured results to the agent.

> Status: **Template / Planned** — structure ready for implementation.

## Intended Tools

| Tool | Description |
|------|-------------|
| `web_search` | Search the web and return top results with title, url, snippet |
| `web_fetch` | Fetch and extract main content from a specific URL |

## Design Goals

- Minimal dependencies
- Clear input/output schemas
- Rate-limit aware
- Safe defaults (no arbitrary code execution)

## Quick Structure

```text
skills/web-search/
├── README.md
├── requirements.txt
├── server.py          # FastMCP implementation
└── tests/             # Optional basic tests
```

## Implementation Notes

Prefer using a reliable search API or a lightweight scraping approach with clear error handling. Always return structured data that the agent can easily parse.
