---
title: "govern-ai-output"
path: /harness-ai/use-harness-ai/govern-ai-output.md
depth: 2
in_degree: 3
out_degree: 5
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- with the Harness MCP Server.
- in Claude Code, Cursor, GitHub Copilot, OpenAI Codex, or Windsurf.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you set up Harness Skills, ensure you have the following:
- **AI coding assistant**: Claude Code, Cursor, GitHub Copilot, OpenAI Codex, or Windsurf.
- **Harness MCP Server**: A configured [MCP server](../../harness-ai/use-harness-ai/connect-with-ai/index.md) for tool execution.
- **Harness API key**: An [API key](../../harness-ai/use-harness-platform/automation/api/add-and-manage-api-keys.md) to authenticate with the Harness platform.
* * *

### How skills workDirect link to heading(how-skills-work)

Skills are markdown files with structured instructions that AI editors load as context. Understanding this flow helps you troubleshoot skill behavior and extend skills with your own workflows.

The repository is designed as a workflow system, not a folder of prompts. Top level instructions \(`CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md`\) establish shared behavior, while individual skills specialize in creation, debugging, governance, and reporting tasks.

When you invoke a skill \(for example, `/create-pipeline`\), the AI reads the skill's instructions and uses the [Harness MCP Server](../../harness-ai/use-harness-ai/connect-with-ai/index.md) tools to execute actions against the Harness platform:

Skills do not embed API schemas directly. Instead, they use the `harness_describe` MCP tool to discover resource schemas at runtime, keeping skills lightweight and always up to date.
* * *

### Set up skillsDirect link to heading(set-up-skills)

You can configure your AI coding assistant to load skill instructions and connect to the Harness MCP Server. The setup instructions for different editors are described below:

#### Claude CodeDirect link to heading(claude-code)

You have two options in Claude Code. Install the skills as plugins, which is the quickest path and lets you take only the platform areas you need, or work from a clone, which also loads the repository level rules in `AGENTS.md`.

To install skills as plugins, run the install command for each plugin you want:

Then invoke a skill by its fully qualified name, such as `/harness-fme:create-feature-flag`. For the list of plugins and the skills each one provides, go to .

To work from a clone instead, clone the skills repository and start Claude Code from it:

Configure the Harness MCP server in `~/.claude/settings.json`:

Skills are auto-discovered from the `CLAUDE.md` file and the `skills/` directory. Invoke a skill by name:

#### CursorDirect link to heading(cursor)

Cursor picks up shared behavior from the project rules, and you point it at individual skills with an `@file` reference.

Cursor auto-loads the project rules from `.cursor/rules/harness.mdc`.
1. Open the `harness-skills` folder in Cursor.
2. Configure the MCP server in `~/.cursor/mcp.json`:
1. Reference skills using `@file`:

#### GitHub CopilotDirect link to heading(github-copilot)

Copilot reads shared instructions from the repository, and you reference individual skills with a `#file` mention.

GitHub Copilot auto-loads instructions from `.github/copilot-instructions.md`.
1. Open the `harness-skills` folder in VS Code.
2. Configure the MCP server in `.vscode/mcp.json`:

For GitHub Copilot on GitHub.com, attach skill files as context in Copilot Chat, or add them as knowledge base references in your Copilot organization settings.

#### OpenAI CodexDirect link to heading(openai-codex)

Codex takes its shared behavior from `AGENTS.md`, and you name the skill file you want in the prompt itself.

Codex auto-loads the `AGENTS.md` file as system instructions.
1. Clone the repository into your working directory:
1. Configure the MCP server in your Codex MCP configuration:
1. Reference skill files as context when prompting:

#### Windsurf and other AI editorsDirect link to heading(windsurf-and-other-ai-editors)

Skills are not tied to a specific editor, so any tool that can load instructions, connect to an MCP server, and reference files can use them.

The skills are plain Markdown files with YAML frontmatter. They work with any AI coding tool that supports:
- **System instructions**: Use `CLAUDE.md` as project level context.
- **MCP servers**: Connect the [Harness MCP Server](https://github.com/harness/mcp-server) for API access.
- **File context**: Reference individual `skills/<category>/<skill-name>/SKILL.md` files in prompts.
* * *

### Next stepsDirect link to heading(next-steps)

Continue with the following topics:
- [Skill catalog](../../harness-ai/use-harness-ai/govern-ai-output/harness-skills.md): Browse the full list of skills grouped by workflow mode.
- [Workflows and reference](../../harness-ai/use-harness-ai/govern-ai-output/workflow-and-references.md): Chain skills into end-to-end workflows and review the skill file structure.

| [Previous PR Summaries & Code Review](../../harness-ai/use-harness-ai/core-capabilities/in-code/code-pr.md) | [Next Skill catalog](../../harness-ai/use-harness-ai/govern-ai-output/harness-skills.md) |

Last updated 1 month ago

Was this helpful?
```
Natural language prompt
  → AI editor loads skill instructions
    → Skill orchestrates MCP tool calls (harness_list, harness_create, etc.)
      → Harness MCP Server
        → Harness Platform APIs
```
```bash
/plugin install harness-fme --marketplace harness/harness-skills
```
```
git clone https://github.com/harness/harness-skills.git
cd harness-skills
claude
```
```
{
 "mcpServers": {
  "harness-mcp-v2": {
   "command": "npx",
   "args": ["-y", "harness-mcp-v2"],
   "env": {
    "HARNESS_API_KEY": "<your-api-key>"
   }
  }
 }
}
```
```
/create-pipeline
Create a CI pipeline for a Node.js app that builds, tests, and pushes a Docker image to ECR
```
```perl
@harness-skills/skills/pipelines/create-pipeline/SKILL.md
Create a CI pipeline for my Go microservice
```
```
{
 "servers": {
  "harness-mcp-v2": {
   "command": "npx",
   "args": ["-y", "harness-mcp-v2"],
   "env": {
    "HARNESS_API_KEY": "<your-api-key>"
   }
  }
 }
}
```
```
#file:harness-skills/skills/pipelines/create-pipeline/SKILL.md
Create a CI/CD pipeline for my Python app
```
```
git clone https://github.com/harness/harness-skills.git
```
```
Using the instructions in harness-skills/skills/pipelines/debug-pipeline/SKILL.md,
diagnose why my deploy pipeline failed
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Skills are specialized prompt templates that teach AI coding assistants how to interact with the Harness platform. Each skill encapsulates the domain knowledge needed to accomplish a specific task, such as generating pipeline YAML, creating services, debugging executions, or analyzing costs.

Invoke the skills using natural language in your editor, and the AI assistant handles the underlying interactions with Harness.

Go to [github.com/harness/harness-skills](https://github.com/harness/harness-skills) to review the source code for Harness skills.