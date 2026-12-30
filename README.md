# go2myapp examples

[go2myapp](https://go2myapp.com) makes one short link and QR code for an app: iPhones go to the App Store, Android phones to Google Play and everyone else to a website. This repository holds a skill and plugin files for AI assistants, and examples for the REST API. The service is hosted, so there is nothing to install.

- MCP server: `https://go2myapp.com/mcp` (streamable HTTP; OAuth 2.1 or an API key)
- API description: https://go2myapp.com/openapi.json
- For models: https://go2myapp.com/llms.txt
- Free plan: 25 links and 200 API requests a month, no card. [All plans](https://go2myapp.com/pricing)

## From an assistant

Claude and ChatGPT: add a custom connector with the address `https://go2myapp.com/mcp`. You sign in on a page of go2myapp and choose whether the assistant may look, make links, or change them.

Claude Code, server only:

```bash
claude mcp add --transport http go2myapp https://go2myapp.com/mcp
```

Claude Code, server and skill:

```
/plugin marketplace add supermalf/go2myapp-examples
/plugin install go2myapp@go2myapp
```

Gemini CLI:

```bash
gemini extensions install https://github.com/supermalf/go2myapp-examples
```

Cursor and other clients: use [mcp.json](mcp.json).

Then ask, for example: "Make a separate link for each of these six shops, named after the town, and give me the QR codes for the printer."

| Tool | What it does |
|---|---|
| `create_link` | Makes a link and its QR code |
| `create_links` | Makes up to 50 at once, one for each shop or poster |
| `list_links`, `get_link` | Finds links, and any with a destination that stopped working |
| `update_link` | Changes where a link goes; the answer holds the old values |
| `test_link` | Opens every destination now and says whether it works |
| `get_stats` | Visits and scans by day, phone, country and referring page |
| `get_advice` | What needs a look, the most urgent first |
| `get_account` | The plan and what is used |

## From a script

Create a key in Settings and keep it in the environment as `GO2MYAPP_KEY`. The examples use placeholder store addresses: put your own in first.

| File | What it does |
|---|---|
| [curl/make-a-link.sh](curl/make-a-link.sh) | Makes one link for both stores and tests it |
| [python/links_from_csv.py](python/links_from_csv.py) | One link and QR code for each row of a CSV file |
| [node/broken-links.mjs](node/broken-links.mjs) | Lists every destination that no longer works |

## Help

support@go2myapp.com. The examples are under the MIT licence; go2myapp is a hosted service by Visian Systems Ltd.
