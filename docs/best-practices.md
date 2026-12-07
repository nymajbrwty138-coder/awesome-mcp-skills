# Best Practices for MCP Skills

## 1. Keep skills focused
One skill = one clear capability. Avoid kitchen-sink servers.

## 2. Write excellent tool descriptions
The description is what the LLM sees. Make it precise.

## 3. Prefer structured returns
Return JSON-like strings or clear key-value data when possible.

## 4. Handle errors gracefully
Never crash the server. Return helpful error messages.

## 5. Minimal dependencies
Fewer dependencies = easier installation and fewer security issues.

## 6. Document configuration
If the skill needs API keys or settings, document them clearly in the README.

## 7. Test with real agents
Always verify the skill works inside Claude Desktop, Cursor, or your target client.
