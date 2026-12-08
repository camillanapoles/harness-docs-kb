---
title: "hosted-mcp"
path: /harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/hosted-mcp.md
depth: 5
in_degree: 5
out_degree: 5
images_b64: 0
---
### Hosted endpointDirect link to heading(hosted-endpoint)

For the primary Harness SaaS control plane, you can use the following URL:

`https://mcp.harness.io/mcp`

If your organization uses a dedicated SaaS cluster or a non-default region, confirm the MCP base URL with [Harness Support](mailto:support@harness.io). The MCP path is typically `/mcp` on that host.

#### Authentication flowDirect link to heading(authentication-flow)

The following flow of control describes how authentication works with hosted MCP configuration:
1. Save the hosted MCP configuration in your client using the URL above.
2. When prompted, sign in with your **Harness email and password** through Harness ID.
3. You may be asked to **confirm your password** on a second Harness ID screen.
4. After a successful login, you return to your editor or terminal. The client loads MCP tools exposed for your account. **Which tools appear depends on your Harness licensing**, consistent with the capabilities of the open source MCP server.
* * *

### Stateless HTTP modeDirect link to heading(stateless-http-mode)

The hosted endpoint runs in stateless HTTP mode in every region except eu1, which differs from the session-based HTTP transport used by :
- **No**`mcp-session-id`**.** The `initialize` response from `https://mcp.harness.io/mcp` does not return an `mcp-session-id` header. This is expected hosted behavior, not an error. If your client logs a missing or unexpected session ID against the hosted endpoint, you can disregard it.
- **Every write is auto-approved, including delete.** The server forces `HARNESS_AUTO_APPROVE_RISK` to `all`, ignores `x-harness-auto-approve-risk`, and disables the elicitation channel entirely. No client receives a confirmation prompt, and the delete fail-closed safeguard in does not apply here.
- **Confirmation is the client's responsibility.** Implement your own confirmation step in the client, or run a [self-hosted deployment](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/self-hosted-deployment.md) instead.
* * *

### OAuth client IDDirect link to heading(oauth-client-id)

When a client asks for an OAuth **client ID** for Harness hosted MCP, use `mcp-client`. For example, with Claude Code's `--client-id` flag or in Cursor's `auth` block.
* * *

### Configure a client for hosted MCPDirect link to heading(configure-a-client-for-hosted-mcp)

Each client below points at the hosted URL instead of running a local process.

#### CursorDirect link to heading(cursor)

Add a hosted MCP entry in Cursor's MCP settings \(for example, **Settings** > **MCP**\), using the HTTP URL and client ID:

After you enable the server, Cursor prompts you to connect and complete Harness ID authentication. For more information, see [Cursor MCP documentation](https://cursor.com/docs/context/mcp).

#### Claude CodeDirect link to heading(claude-code)

For more information, see [Claude Code MCP documentation](https://docs.claude.com/en/docs/claude-code/mcp).

#### WindsurfDirect link to heading(windsurf)

In your Windsurf MCP configuration \(for example, `~/.codeium/windsurf/mcp_config.json` on macOS and Linux, or `%USERPROFILE%.codeium\windsurf\mcp_config.json` on Windows\), add a server entry that points at the hosted URL and supplies the client ID:

For more information, see [Windsurf MCP documentation](https://docs.windsurf.com/windsurf/cascade/mcp#model-context-protocol-mcp).

#### Visual Studio CodeDirect link to heading(visual-studio-code)

Add an HTTP MCP server in `.vscode/mcp.json` \(workspace\) or your [user MCP configuration](https://code.visualstudio.com/docs/copilot/chat/mcp-servers). VS Code negotiates OAuth with the server when supported:

Accept any trust prompt for the server, then follow Copilot chat prompts to sign in with Harness when authentication is required. For more information, see [VS Code MCP configuration reference](https://code.visualstudio.com/docs/copilot/reference/mcp-configuration).
* * *

### TroubleshootingDirect link to heading(troubleshooting)

Invalid credentials error when connecting to Hosted MCP through OAuth

OAuth has not been enabled for your Harness account. This is the most common issue when first setting up Hosted MCP, and it occurs even when the same credentials work for a normal Harness login. Contact Harness Support to request OAuth enablement and account data migration, then retry the connection once support confirms the migration is complete.

Hosted MCP sign-in fails at the SAML or OIDC Identity Provider with a reply URL or redirect URI mismatch

The MCP-specific ACS URL \(SAML\) or redirect URI \(OIDC\) is missing from your Identity Provider, so the IdP rejects the MCP authentication response even though Harness platform login works. In Harness, go to Account Settings > Security and Governance > Authentication, edit your SAML or OIDC provider, and copy the value from Additional Reply URL for MCP \(Optional\). Add that exact value to your Harness application in the IdP, then retry the connection. For per-IdP steps, see [Single Sign-On \(SSO\) for Harness MCP](../../../../../harness-platform/use-harness-platform/authentication/single-sign-on-for-harness-mcp.md).

Hosted MCP sign-in returns a 404 after you add the MCP URL in Okta

Okta assigns every new entry under Other Requestable SSO URLs a default Index of 0, which is the index already used by your Harness platform login URL. When both URLs share index 0 they collide, and MCP requests return a 404 even though the MCP URL itself is correct. In the Okta Admin Console, edit the MCP URL under SAML Settings > Other Requestable SSO URLs and set its Index to a higher value, such as 1. For per-IdP steps, see [Single Sign-On \(SSO\) for Harness MCP](../../../../../harness-platform/use-harness-platform/authentication/single-sign-on-for-harness-mcp.md).

Hosted MCP sign-in returns a 400 Bad SAML request in Okta

Okta can reject the MCP sign-in request with a 400 Bad Request and the message Bad SAML request. The cause is not confirmed. In the Okta Admin Console, go to SAML Settings and confirm that Allow this app to request other SSO URLs is enabled, and that the MCP URL under Other Requestable SSO URLs exactly matches the Additional Reply URL for MCP value displayed in Harness. For per-IdP steps, see [Single Sign-On \(SSO\) for Harness MCP](../../../../../harness-platform/use-harness-platform/authentication/single-sign-on-for-harness-mcp.md). If the error persists, contact Harness Support and include the time of the failed sign-in attempt.

The initialize response from mcp.harness.io has no mcp-session-id header

This is expected. The hosted endpoint runs in stateless HTTP mode and does not issue an `mcp-session-id`, unlike the session-based HTTP transport used by . If your client or a troubleshooting step tells you to send an `mcp-session-id` header, that guidance applies to a self-hosted server, not to Hosted MCP. Go to for what else differs on the hosted endpoint.
* * *

### Next stepsDirect link to heading(next-steps)
- [Tools reference](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/tools-reference.md): Review tools available through the hosted endpoint.
- [Approvals and safety](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/approvals-and-safety.md): Understand how write operations request confirmation.
- [Self-hosted deployment](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/self-hosted-deployment.md): Run the server yourself with Docker or Kubernetes instead.

| [Previous Configure AI Clients](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/configure-ai-clients.md) | [Next Self-Hosted Deployment](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/self-hosted-deployment.md) |

Last updated 4 days ago

Was this helpful?
```
{
 "mcpServers": {
  "harness-hosted": {
   "url": "https://mcp.harness.io/mcp",
   "auth": {
    "CLIENT_ID": "mcp-client"
   }
  }
 }
}
```
```bash
claude mcp add --transport http \

 --client-id mcp-client \

 harness-hosted-mcp https://mcp.harness.io/mcp
```
```
{
 "servers": {
  "harness-hosted": {
   "type": "http",
   "url": "https://mcp.harness.io/mcp"
  }
 },
 "inputs": []
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness provides a **hosted MCP** endpoint for **Harness SaaS** customers. You add the hosted URL to your MCP-compatible client, and when you first connect, you complete **OAuth through Harness ID** \(browser or embedded sign-in, depending on the client\). After authentication, the server runs MCP **on your behalf** using your Harness user identity, including **RBAC** and permissions from the platform. You do **not** configure a Harness API key in the client for this flow.

Hosted MCP requires **OAuth to be enabled** on your Harness account. Contact [**Harness Support**](https://support.harness.io/) to enable OAuth before you use Hosted MCP. Without OAuth enabled, you receive authentication errors even when your Harness login credentials are valid.

If your account authenticates through a SAML or OIDC Identity Provider, sign-in also requires an MCP-specific ACS URL \(SAML\) or redirect URI \(OIDC\) in that Identity Provider. Add it by following [Single Sign-On \(SSO\) for Harness MCP](../../../../../harness-platform/use-harness-platform/authentication/single-sign-on-for-harness-mcp.md) before you configure a client.

**SAAS ONLY**

Hosted MCP with OAuth is available for **Harness SaaS** accounts only. If you run the MCP server self-hosted or open source, use an API key instead. Go to [Configure your AI client](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/configure-ai-clients.md) to set up API key authentication. **OAuth for open source and self-hosted MCP is coming soon.**

**USING HOSTED MCP IN A WORKER AGENT?**

The OAuth endpoint on this page is for interactive MCP clients. For a Worker Agent, create an MCP Server connector with the cluster-specific URL and an `X-Api-Key` header instead. Go to the **Configure MCP connectors** section of the Worker Agent configuration page for the URL for your cluster.