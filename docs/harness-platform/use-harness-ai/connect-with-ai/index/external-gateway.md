---
title: "external-gateway"
path: /harness-platform/use-harness-ai/connect-with-ai/index/external-gateway.md
depth: 4
in_degree: 2
out_degree: 6
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Before you connect MCP-compatible clients, ensure you have the following:
- **Harness account access**: You need a Harness account on Harness SaaS.
- **Harness personal access token \(PAT\)**: Create a PAT in the format `pat.<accountId>.<tokenId>.<secret>`. Go to **My Profile** > **API Keys** > **\+ New API Key** and create a token. Go to [Manage API keys](../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) for detailed instructions.
- **Account ID**: Your Harness account ID. You can find it in the browser URL when you are signed in, or in **Account Settings** > **Overview**.
- **Harness instance URL**: The URL you use to sign in to Harness, such as `https://your-company.harness.io`. Use your account's instance URL, not a generic regional or cluster URL.
* * *

## Choose an authentication patternDirect link to heading(choose-an-authentication-pattern)

Harness MCP supports two authentication patterns. Only one of them works through an external gateway.

Pattern

Endpoint

Works through an external gateway?

Notes

Hosted OAuth \(Harness ID\)

`https://mcp.harness.io/mcp`

No. The OAuth redirect flow is designed for direct client connections and does not survive being proxied.

Used by direct client connections. SAML and OIDC accounts also need an MCP-specific ACS URL or redirect URI in the Identity Provider. Go to [Single Sign-On \(SSO\) for Harness MCP](../../../../harness-platform/use-harness-platform/authentication/single-sign-on-for-harness-mcp.md).

PAT-based external MCP

`https://<HOSTURL>/mcp-server-external/mcp`

Yes. This is the supported path through gateways and proxies.

Same endpoint pattern used by Worker Agent MCP connectors.

If anything sits between your client and Harness, use the PAT-based external MCP endpoint. Use OAuth for direct connections only.
* * *

## Configure the connectionDirect link to heading(configure-the-connection)

Point your gateway or client at the external MCP endpoint for your Harness instance, and pass your PAT and account ID as headers:

Replace the placeholders as follows:
- `<HOSTURL>`: Your Harness instance URL, such as `your-company.harness.io`.
- `<PAT>`: Your Harness personal access token.
- `<ACCOUNT_ID>`: Your Harness account ID.

Go to for the per-cluster external MCP endpoints.
* * *

## Configure a gatewayDirect link to heading(configure-a-gateway)

The gateway authenticates your clients, forwards MCP requests to the Harness external endpoint, and preserves the required Harness authentication headers \(`X-Api-Key` and `Harness-Account`\) on outbound requests.
- **AWS Bedrock AgentCore Gateway**: Configure inbound authentication, for example JWT-based authorization with your Identity Provider, at the gateway. Configure the Harness external MCP endpoint as the outbound target with the PAT headers. For the gateway-side flow, go to the AWS guidance on [connecting MCP servers to Amazon Bedrock AgentCore Gateway](https://aws.amazon.com/blogs/machine-learning/connecting-mcp-servers-to-amazon-bedrock-agentcore-gateway-using-authorization-code-flow/).
- **Kong AI Gateway**: Configure Kong to proxy MCP traffic to the Harness external MCP endpoint and inject the PAT headers on the outbound request. The gateway operator configures and owns client authentication at the gateway, for example OIDC with your Identity Provider. Go to the [Kong MCP documentation](https://developer.konghq.com/mcp/) for more information.

If you run the open source Harness MCP server yourself, you can also place it behind an MCP-compliant gateway. Go to [Self-hosted deployment](../../../../harness-platform/use-harness-ai/connect-with-ai/index/self-hosted-deployment.md) for that topology.
* * *

## Authentication and ownershipDirect link to heading(authentication-and-ownership)

Layer

Owner

Gateway-side authentication \(Identity Provider, IAM, and so on\)

Gateway operator

The gateway terminates your organization's authentication and forwards requests to Harness.

Gateway-to-Harness routing

The gateway points at the Harness external MCP endpoint for your instance.

Harness-side authentication \(PAT validation, account scoping\)

Harness

Validated on the `mcp-server-external/mcp` endpoint. Requests run with the permissions of the PAT's user, consistent with platform RBAC.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

OAuth sign-in redirect fails when connecting through a gateway or proxy

Hosted MCP OAuth is designed for direct client connections and does not work when proxied through a gateway. Use the PAT-based external MCP endpoint \(`https://<HOSTURL>/mcp-server-external/mcp`\) with the `X-Api-Key` and `Harness-Account` headers instead.

Connection error or unreachable host when connecting through a gateway

Verify that the gateway targets your Harness instance URL, the URL you use to sign in such as `https://your-company.harness.io`, and not a generic regional or cluster URL. Confirm the full endpoint is `https://<HOSTURL>/mcp-server-external/mcp`.

401 unauthorized response from the Harness external MCP endpoint

Confirm the `X-Api-Key` header contains a valid Harness personal access token in the format `pat.<accountId>.<tokenId>.<secret>`, that the `Harness-Account` header matches your account ID, and that the gateway forwards both headers on outbound requests.
* * *

## Next stepsDirect link to heading(next-steps)
- [Harness MCP Server](../../../../harness-platform/use-harness-ai/connect-with-ai/index.md): Overview of the server, tools, and resource types.
- [Harness Hosted MCP](../../../../harness-platform/use-harness-ai/connect-with-ai/index/hosted-mcp.md): Connect directly with OAuth when no gateway is involved.
- [Configure your AI client](../../../../harness-platform/use-harness-ai/connect-with-ai/index/configure-ai-clients.md): Client-specific setup for Claude, Cursor, VS Code, and more.

| [Previous Hosted MCP](../../../../harness-platform/use-harness-ai/connect-with-ai/index/hosted-mcp.md) | [Next Self-Hosted Deployment](../../../../harness-platform/use-harness-ai/connect-with-ai/index/self-hosted-deployment.md) |

Last updated 7 days ago

Was this helpful?
```
"harness-mcp": {
 "url": "https://<HOSTURL>/mcp-server-external/mcp",
 "headers": {
  "X-Api-Key": "<PAT>",
  "Harness-Account": "<ACCOUNT_ID>"
 }
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Some organizations route AI traffic through their own gateway or proxy, for example AWS Bedrock AgentCore Gateway or Kong AI Gateway, to apply their own authentication, observability, or governance controls before traffic reaches Harness. This page explains how to connect to the Harness MCP server in that topology.

The key decision is which authentication pattern to use. The hosted MCP endpoint uses OAuth through Harness ID, which is designed for direct client connections and does not work behind a proxy. When a gateway sits between your client and Harness, use the PAT-based external MCP endpoint instead.