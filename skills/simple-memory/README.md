# Simple Memory Skill

A **ready-to-use** MCP skill that gives your AI agent simple persistent key-value memory.

### What it does
- `memory_set` → Save a value with a key
- `memory_get` → Retrieve a value by key
- `memory_list` → List all stored keys
- `memory_delete` → Delete a key

Data is stored in a local JSON file (`memory.json`).

---

### Requirements

```bash
pip install mcp
```

---

### How to run

```bash
python server.py
```

Or add it to your MCP client configuration (Claude Desktop, Cursor, etc.).

Example config for Claude Desktop:

```json
{
  "mcpServers": {
    "simple-memory": {
      "command": "python",
      "args": ["/path/to/skills/simple-memory/server.py"]
    }
  }
}
```

---

### Tools provided

| Tool | Description |
|------|-------------|
| `memory_set` | Store a key-value pair |
| `memory_get` | Get value by key |
| `memory_list` | List all keys |
| `memory_delete` | Delete a key |

---

### Status
**Ready to use**
