---
title: "harness-gemini-extension"
path: /harness-ai/new-experience/use-harness-ai/ide-and-integrations/harness-gemini-extension.md
depth: 4
in_degree: 3
out_degree: 3
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
- .
* * *

## Before you beginDirect link to heading(before-you-begin)

Before you install and use the Harness MCP extension with Gemini CLI, ensure you have the following:
- **Harness MCP Server**: Installed and configured. Go to [Harness MCP Server](../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/harness-mcp-server.md) for more information on installation.
- **Gemini CLI**: Installed \(requires Node.js v18 or later\). Go to [Gemini CLI](https://github.com/google-gemini/cli) for more information on installation.
- **Harness API key**: An active API key with required permissions for your organization and projects.
- **Docker**: Installed and running \(required for running the MCP server\).
* * *

## IntroductionDirect link to heading(introduction)

Harness MCP with Gemini CLI brings Harness directly into the developer's command line, turning DevOps tasks into natural language conversations. Developers can instantly generate and modify pipelines, analyze failed executions with AI-powered insights, and create or manage connectors without navigating the Harness UI. Teams gain faster feedback loops, reduced context switching, and easier governance by surfacing policy checks and approval flows directly in the CLI. This integration empowers developers to move from idea to deployment in minutes, improving productivity, accelerating time-to-market, and ensuring every action aligns with enterprise standards.
* * *

## Install the Harness MCP extensionDirect link to heading(install-the-harness-mcp-extension)

Install the extension directly from the GitHub repository:
* * *

## Configure Harness accessDirect link to heading(configure-harness-access)

Export your Harness API key as an environment variable:

### Optional environment variablesDirect link to heading(optional-environment-variables)

Configure additional environment variables to set defaults for your Harness instance:
- **HARNESS\_DEFAULT\_ORG\_ID**: Set a default organization ID to scope commands to a specific organization.
- **HARNESS\_DEFAULT\_PROJECT\_ID**: Set a default project ID to scope commands to a specific project.
- **HARNESS\_BASE\_URL**: Set the Harness instance base URL \(defaults to `https://app.harness.io`\).
* * *

## Start using Gemini with HarnessDirect link to heading(start-using-gemini-with-harness)

Launch Gemini CLI to begin interacting with Harness using natural language:
* * *

## Example promptsDirect link to heading(example-prompts)

Use natural language prompts to perform Harness operations directly from the CLI.

### Pipeline managementDirect link to heading(pipeline-management)

### Error analysisDirect link to heading(error-analysis)

### Service discoveryDirect link to heading(service-discovery)

### Policy and approvalsDirect link to heading(policy-and-approvals)
* * *

## How it worksDirect link to heading(how-it-works)

The extension uses Docker to run the Harness MCP server with the following configuration:
- **Docker image**: `harness/mcp-server:latest`
- **Communication**: Standard input/output \(stdio\)
- **Environment**: Inherits your `HARNESS_API_KEY` and other Harness environment variables
- **Base URL**: Defaults to `https://app.harness.io`
* * *

## Extension managementDirect link to heading(extension-management)

Manage your Gemini CLI extensions with these commands.

### List installed extensionsDirect link to heading(list-installed-extensions)

### Update the extensionDirect link to heading(update-the-extension)

### Disable the extensionDirect link to heading(disable-the-extension)

### Uninstall the extensionDirect link to heading(uninstall-the-extension)
* * *

## Best practicesDirect link to heading(best-practices)

Follow these best practices to ensure secure and efficient use of the Harness MCP extension.
- **Secrets management**: Keep all API keys in environment variables. Never hardcode API keys in scripts or configuration files.
- **Review before applying**: Always review generated YAML configurations and pipeline definitions before applying them to your Harness instance.
- **RBAC enforcement**: The Harness MCP enforces Role-Based Access Control \(RBAC\), so ensure your API key has the correct permissions for the operations you intend to perform.
- **Scope management**: Use organization and project environment variables to set appropriate defaults and reduce the need to specify scope in every command.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Extension installation fails or cannot connect to GitHub repository

Ensure you have a valid internet connection and that Docker is running. Verify that the GitHub repository https://github.com/harness/mcp-server is accessible and that you have permission to pull Docker images.

Authentication fails with INVALID\_API\_KEY or permission errors

Verify your HARNESS\_API\_KEY is valid and has appropriate permissions for the target organization and project. Check that the API key has not expired. Ensure you are using the correct HARNESS\_BASE\_URL for your Harness instance.

Docker container fails to start or extension cannot communicate with MCP server

Ensure Docker is installed and running on your system. Verify you have permission to pull Docker images and that the Docker daemon is active. Check Docker logs for specific error messages if container startup fails.
* * *

## Next stepsDirect link to heading(next-steps)
- [Harness MCP GitHub Repository](https://github.com/harness/mcp-server): Review the MCP server source code and contribute to development.
- [Gemini CLI Extensions Documentation](https://ai.google.dev/gemini-api/docs/cli): Learn more about Gemini CLI capabilities and extension development.
- [Harness MCP Server](../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/harness-mcp-server.md): Review advanced MCP configuration and deployment options.

| [Previous Grok Bot Connector](../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/grok-bot-connector.md) | [Next Chat History & Memory](../../../../harness-ai/new-experience/personalization/memory-chat-history.md) |

Last updated 2 months ago

Was this helpful?
```
gemini extensions install https://github.com/harness/mcp-server
```
```
export HARNESS_API_KEY="your_api_key_here"
```
```
gemini
```
```
Create a Harness pipeline that deploys a Kubernetes service using the account-level template "Golden Pipeline Template".
```
```
Why did my last Harness CD pipeline named go deploy fail? Suggest a fix.
```
```
Show me all services connected to my production pipelines in Harness.
```
```
Configure a Pipeline that has a Harness Approval stage that requires the account administrator user group to approve. Minimum 2 users must approve.
```
```
gemini extensions list
```
```
gemini extensions update harness-platform
```
```
gemini extensions disable harness-platform
```
```
gemini extensions uninstall harness-platform
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Model Context Protocol \(MCP\) integrates seamlessly with Gemini CLI, enabling developers to interact with Harness directly from their terminal. With this extension, you can create pipelines, troubleshoot executions, and manage connectors using natural language prompts. This integration brings the power of Harness into the command line, reducing context switching and accelerating developer workflows.