# Awesome MCP Skills

**A curated collection of high-quality, ready-to-use MCP (Model Context Protocol) skills for AI agents.**

This repository focuses on skills that are actually useful — clean, well-documented, and ready to plug into agent frameworks.

> Goal: Make it easy for anyone to give their AI agents real capabilities without reinventing the wheel.

---

## Ready-to-Use Skills

| Skill | Description | Status |
|-------|-------------|--------|
| **[simple-memory](./skills/simple-memory)** | Persistent key-value memory for agents (`set`, `get`, `list`, `delete`) | ✅ Ready |
| web-search | Clean web search capability | Planned |
| file-system | Safe file operations | Planned |
| code-executor | Controlled code execution | Planned |

---

## Quick Start (Simple Memory)

```bash
cd skills/simple-memory
pip install -r requirements.txt
python server.py
```

Then add it to your MCP client (Claude Desktop, Cursor, etc.).

---

## Structure

```text
awesome-mcp-skills/
├── skills/
│   └── simple-memory/     ← Fully working example
├── templates/             ← Skill templates
├── examples/
└── docs/
```

---

## Why this exists

Most MCP examples are either too basic or too messy.  
This collection prioritizes:

- Clear purpose
- Good documentation
- Consistent structure
- Real-world usefulness
- Easy installation / usage

---

## Contributing

Want to add a skill?

- Keep it focused on one clear capability
- Include a good README
- Prefer minimal dependencies
- Make it easy to understand and reuse

Pull requests are welcome.

---

## Related Projects

- [mcp-skill-forge](https://github.com/nymajbrwty138-coder/mcp-skill-forge)
- [skillsmith](https://github.com/nymajbrwty138-coder/skillsmith)
- [ai-agent-toolkit](https://github.com/nymajbrwty138-coder/ai-agent-toolkit)

---

## License

MIT

---

**Star this repo** if you want more high-quality MCP skills.
