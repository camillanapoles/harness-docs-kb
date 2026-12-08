---
title: "anthropic-harness-connector"
path: /harness-ai/new-experience/use-harness-ai/ide-and-integrations/anthropic-harness-connector.md
depth: 4
in_degree: 3
out_degree: 7
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
- .
- .
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you configure the Anthropic Harness Connector, ensure you have the following:
- **Harness SaaS account**: An active Harness SaaS account, which is the deployment type that [hosted MCP with OAuth](../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/hosted-mcp.md) supports.
- **OAuth enabled**: OAuth enabled at the account level, which [Harness Support](https://support.harness.io/) turns on for your account.
- **SSO configured for MCP**: On a SAML or OIDC Identity Provider, the MCP-specific ACS URL or redirect URI added to your IdP, as described in [Single Sign-On \(SSO\) for Harness MCP](../../../../harness-platform/use-harness-platform/authentication/single-sign-on-for-harness-mcp.md).
- **Harness permissions**: A [role](../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/add-manage-roles.md) with **View** on the resources you query, plus **Create/Edit** and **Execute** on any resource you want Claude to change or run.
- **Claude account**: An active Claude Pro, Max, Team, or Enterprise account, where on Team and Enterprise plans an organization Owner adds the connector first.
* * *

### Set up the connectorDirect link to heading(set-up-the-connector)

#### Enable OAuth for your Harness accountDirect link to heading(enable-oauth-for-your-harness-account)

Harness Support enables OAuth for your account. To raise the request, do the following:
1. Find your Harness **Account ID** in **Account Settings** > **Overview**.
2. Open a ticket with [Harness Support](https://support.harness.io/) requesting OAuth enablement and account data migration for that Account ID.
3. Wait for Support to confirm that the migration is complete, then connect Harness to Claude.

#### Connect Harness to ClaudeDirect link to heading(connect-harness-to-claude)

Select the tab for your Claude plan.

On Pro and Max plans, you add and authorize the connector yourself:
1. Sign in to [claude.ai](https://claude.ai/).
2. Select your profile icon, then select **Settings**.
3. Select **Customize**, then select **Connectors**.
4. Locate **Harness.io** in the connectors list.
5. Click **Connect** to start the OAuth flow.
6. Sign in with your Harness credentials when prompted.
7. Review the requested permissions, then click **Authorize**.

An organization Owner does the following:
1. Sign in to [claude.ai](https://claude.ai/) as an organization Owner.
2. Select **Organization settings**, then select **Connectors**.
3. Click **Add**, then select **Harness.io** from the directory.
4. Confirm the addition to make the connector available to the organization.

Each member then authorizes the connector with their own Harness identity:
1. Select your profile icon, then select **Settings**.
2. Select **Customize**, then select **Connectors**.
3. Locate **Harness.io**, then click **Connect**.
4. Sign in with your Harness credentials, then click **Authorize**.

**ADD IT AS A CUSTOM CONNECTOR**

If the directory entry is unavailable on your plan, add the hosted MCP endpoint as a custom connector. Use the URL `https://mcp.harness.io/mcp` and the OAuth client ID `mcp-client`.

#### Enable the connector in a conversationDirect link to heading(enable-the-connector-in-a-conversation)

Enable the connector in each conversation where you want Claude to call Harness tools:
1. Click the **\+** icon in the chat composer.
2. Select **Connectors**.
3. Turn on **Harness.io** for that conversation.
* * *

### Use the connectorDirect link to heading(use-the-connector)

Reference Harness resources in plain language, and Claude calls the matching Harness tools.

#### Example promptsDirect link to heading(example-prompts)

These prompts show the read and write requests the connector handles:
- "Show me the last 5 failed pipeline executions in my production project."
- "What services are deployed in the staging environment?"
- "Summarize the DORA metrics for my team this week."
- "Why did my latest CD pipeline fail?"
- "What is our cloud spend this month compared to last month?"
- "Trigger the staging deploy for the api-gateway pipeline."

#### How permissions and confirmations workDirect link to heading(how-permissions-and-confirmations-work)

The connector acts as your Harness user, so Harness RBAC applies to every request. Claude reports that it could not retrieve a resource when your role lacks access to it. To widen access, an administrator updates your role in Harness.

Write operations depend on MCP elicitation, the mechanism that asks you to confirm a change before Harness applies it. In a client without elicitation support, Harness applies create, update, and execute operations with no confirmation dialog, and blocks delete operations so Claude cannot remove a resource:
- **Claude Desktop**: Elicitation support is pending, so writes apply without a confirmation dialog and deletes are blocked.
- **Claude web and mobile apps**: The does not list these apps yet, so treat write confirmation as unavailable on both.

Grant **Create/Edit** and **Execute** only on the resources you intend Claude to change, because the Claude apps apply those changes without a confirmation step.

For more information about the full tool list, see [Harness MCP Server](../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/harness-mcp-server.md).
* * *

### Remove the connectorDirect link to heading(remove-the-connector)

To remove the connector, do the following:
1. Sign in to [claude.ai](https://claude.ai/).
2. Select your profile icon, then select **Settings**.
3. Select **Customize**, then select **Connectors**.
4. Locate **Harness.io**, then click **Remove**.

This revokes the OAuth token, and Claude loses access to Harness in existing conversations. Claude does not support editing a connector entry, so remove it and add it again to change its configuration. On Team and Enterprise plans, an Owner removes the organization-level entry from **Organization settings** > **Connectors** to remove it for every member.
* * *

### TroubleshootingDirect link to heading(troubleshooting)

Harness Hosted MCP OAuth fails with invalid credentials

OAuth is not enabled on the account. Open a ticket at support.harness.io with your Harness Account ID and request OAuth enablement and account data migration, then retry the connection.

Harness connector is connected but returns no resources

Confirm your Harness user has View permission on the resources you are querying. The connector runs as your Harness user, so RBAC restrictions on your role apply to every request.

Claude does not call the Harness connector

The connector is not enabled for that conversation. Click the \+ icon in the chat composer, select Connectors, and turn on Harness.io, then send the request again.

Harness.io is missing from Claude connector settings

On Team and Enterprise plans an organization Owner must add the connector under Organization settings > Connectors before members can connect it. Ask an Owner to add it, then reload your Connectors panel.
* * *

### Next stepsDirect link to heading(next-steps)
- [Harness MCP Server](../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/harness-mcp-server.md): Connect Claude Code, Cursor, Windsurf, and VS Code to the same hosted endpoint.
- [Harness AI Cursor Plugin](../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/cursor-plugin.md): Use Harness inside the Cursor IDE.
- [Harness Skills](../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/harness-skills.md): Extend Claude Code with structured Harness workflows.

| [Previous Skills](../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/harness-skills.md) | [Next Grok Bot Connector](../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/grok-bot-connector.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Anthropic Harness Connector is an integration in the [Claude connectors directory](https://claude.com/connectors/harness) that brings Harness platform context into the Claude apps. Once connected, you can query pipelines, deployments, services, and cloud costs through natural language, and you can ask Claude to act on them, such as triggering a build or toggling a feature flag.

The connector is backed by the [Harness Hosted MCP Server](../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/harness-mcp-server.md), which provides 11 consolidated tools and 139 resource types across the Harness platform over the [Model Context Protocol \(MCP\)](https://modelcontextprotocol.io/introduction). It authenticates with OAuth against your Harness account, so you do not create an API key or a personal access token \(PAT\) for it.

You connect the connector once in your Claude account, and it applies to the Claude web, desktop, and mobile apps. Claude Code, Cursor, Windsurf, and VS Code connect to the [hosted MCP endpoint](../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/hosted-mcp.md) instead.