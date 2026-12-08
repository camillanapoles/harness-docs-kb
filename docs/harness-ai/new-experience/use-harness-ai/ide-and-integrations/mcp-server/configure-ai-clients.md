---
title: "configure-ai-clients"
path: /harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/configure-ai-clients.md
depth: 5
in_degree: 5
out_degree: 5
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Before you configure AI client, ensure you have the following:
- **Harness API key**: A PAT in the format `pat.<accountId>.<tokenId>.<secret>`. Go to [Harness MCP Server](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/harness-mcp-server.md) to review prerequisites.
- **Node.js**: Required for `npx`. Go to to review other options.

`HARNESS_ORG` and `HARNESS_PROJECT` are optional. Agents can discover orgs and projects dynamically using `harness_list(resource_type="organization")` and `harness_list(resource_type="project")`. Set them only when you want to pin a default scope. The deprecated names `HARNESS_DEFAULT_ORG_ID` and `HARNESS_DEFAULT_PROJECT_ID` are still accepted for backward compatibility.

**TROUBLESHOOT**`NPX ENOENT`**OR**`NODE: NO SUCH FILE OR DIRECTORY`

GUI apps \(Cursor, Claude Desktop, Windsurf, VS Code\) do not inherit your shell's `PATH`, so they often cannot find `npx` or `node`. Fix this by using absolute paths and explicitly setting `PATH` in the `env` block:

```
{
 "mcpServers": {
  "harness": {
   "command": "/absolute/path/to/npx",
   "args": ["-y", "harness-mcp-v2"],
   "env": {
    "HARNESS_API_KEY": "pat.xxx.xxx.xxx",
    "PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
   }
  }
 }
}
```
Find your paths with `which npx` and `which node` in a terminal. Common locations:
- **Homebrew \(macOS\)**: `/opt/homebrew/bin/npx`
- **nvm**: `~/.nvm/versions/node/v20.x.x/bin/npx` \(run `nvm which current` for the exact path\)
- **System Node**: `/usr/local/bin/npx`
* * *

### Claude DesktopDirect link to heading(claude-desktop)

To set up AI client on Claude Desktop, navigate to the file location specified below:
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%/Claude/claude_desktop_config.json`
* * *

### Claude CodeDirect link to heading(claude-code)

To set up AI client on Claude code, run the following commands on the terminal:

Then set `HARNESS_API_KEY` in your environment or `.env` file.
* * *

### CursorDirect link to heading(cursor)

To set up AI client on Cursor, add the following JSON file to `.cursor/mcp.json`, and replace the Harness API key appropriately:
* * *

### VS CodeDirect link to heading(vs-code)

To set up AI client on VS Code, add the following JSON file to `.vscode/mcp.json` or to your VS Code settings, and replace the Harness API key appropriately:
* * *

### WindsurfDirect link to heading(windsurf)

To set up AI client on Windsurf, add the following JSON file to `~/.windsurf/mcp.json`, and replace the Harness API key appropriately:
* * *

### Gemini CLIDirect link to heading(gemini-cli)

To set up AI client on Gemini CLI, add the following JSON file to `~/.gemini/settings.json`, and replace the Harness API key appropriately:

#### Gemini CLI ExtensionsDirect link to heading(gemini-cli-extensions)

You can install AI client using Gemini CLI Extensions. You can run the following command in your terminal:
* * *

### Amazon Q Developer CLIDirect link to heading(amazon-q-developer-cli)

To set up AI client on Amazon Q Developer CLI, add the following JSON file to `~/.aws/amazonq/mcp.json`, and replace the Harness API key appropriately:
* * *

### Next stepsDirect link to heading(next-steps)
- [Tools reference](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/tools-reference.md): Review the tools your agent can now call.
- [Environment variables](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/environment-variables.md): Restrict scope, enable read-only mode, or filter toolsets.
- [Troubleshooting](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/troubleshooting.md): Resolve connection and configuration errors.

| [Previous MCP Server](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/harness-mcp-server.md) | [Next Hosted MCP](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/hosted-mcp.md) |

Last updated 2 months ago

Was this helpful?
```
claude mcp add harness -- npx harness-mcp-v2
```
```
{
 "mcp": {
  "servers": {
   "harness": {
    "command": "npx",
    "args": ["harness-mcp-v2"],
    "env": {
     "HARNESS_API_KEY": "pat.xxx.xxx.xxx"
    }
   }
  }
 }
}
```
```
gemini extensions install https://github.com/harness/mcp-server
export HARNESS_API_KEY="pat.xxx.xxx.xxx"
gemini
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Add the Harness MCP Server to your editor or terminal so your AI assistant can call Harness tools. Each client below uses the same `npx harness-mcp-v2` command with a Harness API key supplied through the `env` block.