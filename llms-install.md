# Installing the go2myapp MCP server

It is a hosted server. There is nothing to clone, build or run.

1. Add `https://go2myapp.com/mcp` as a streamable HTTP server:

```json
{ "mcpServers": { "go2myapp": { "type": "http", "url": "https://go2myapp.com/mcp" } } }
```

2. When the client connects, a page of go2myapp opens. The person signs in there and chooses whether you may only look, make links, or also change them. An account is free at https://go2myapp.com/signup.
3. If the client can't sign in that way, the person can create an API key in Settings and send it as `Authorization: Bearer g2_…`. Keep it in an environment variable, not in the chat or in a file that is shared.
4. Call `get_account` to check that it works.
