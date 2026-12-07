<div align="center">

# Awesome MCP Skills

**A curated collection of high-quality, ready-to-use MCP skills for AI agents**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![MCP](https://img.shields.io/badge/Protocol-MCP-7c5cff)](https://modelcontextprotocol.io)
[![Skills](https://img.shields.io/badge/Skills-Ready-22d3ee)](./skills)

</div>

---

### Why this exists

Most MCP examples are either too basic or too messy.  
This collection prioritizes:

- Clear purpose
- Good documentation
- Consistent structure
- Real-world usefulness
- Easy installation

---

### Ready-to-Use Skills

| Skill | Description | Status |
|-------|-------------|--------|
| **[simple-memory](./skills/simple-memory)** | Persistent key-value memory for agents (`set`, `get`, `list`, `delete`) | Ready |
| [web-search](./skills/web-search) | Clean web search capability | Template |
| file-system | Safe and structured file operations | Planned |
| code-executor | Controlled code execution environment | Planned |

---

### Quick Start — Simple Memory

```bash
cd skills/simple-memory
pip install -r requirements.txt
python server.py
```

Then add it to your MCP client configuration (Claude Desktop, Cursor, etc.).

---

### Structure

```text
awesome-mcp-skills/
├── skills/
│   ├── simple-memory/     ← Fully working example
│   └── web-search/        ← Template
├── templates/             ← Skill templates
├── docs/                  ← Best practices
└── examples/
```

---

### Creating a New Skill

1. Copy `templates/skill-template`
2. Implement your tools with FastMCP
3. Write a clear README
4. Open a Pull Request

See [docs/best-practices.md](./docs/best-practices.md) for guidelines.

---

### Related Projects

- [mcp-skill-forge](https://github.com/nymajbrwty138-coder/mcp-skill-forge)
- [skillsmith](https://github.com/nymajbrwty138-coder/skillsmith)
- [ai-agent-toolkit](https://github.com/nymajbrwty138-coder/ai-agent-toolkit)
- [neural-prompt-lab](https://github.com/nymajbrwty138-coder/neural-prompt-lab)

---

### Contributing

Want to add a skill?

- Keep it focused on one clear capability
- Include a good README
- Prefer minimal dependencies
- Make it easy to understand and reuse

Pull requests are welcome.

---

<div align="center">

**Star this repo** if you want more high-quality MCP skills.

</div>
