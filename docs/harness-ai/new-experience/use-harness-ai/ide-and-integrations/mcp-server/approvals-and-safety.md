---
title: "approvals-and-safety"
path: /harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/approvals-and-safety.md
depth: 5
in_degree: 9
out_degree: 4
images_b64: 0
---
### ElicitationDirect link to heading(elicitation)

Write tools \(`harness_create`, `harness_update`, `harness_delete`, `harness_execute`\) use [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#elicitation) to prompt the user for confirmation before making changes.
1. The LLM calls a write tool \(for example, `harness_create` with a pipeline body\).
2. The server sends an elicitation request to the client with a summary of the operation.
3. The user sees the details and clicks **Accept** or **Decline**.
4. If accepted, the operation proceeds. If declined, it is blocked.

Client

Elicitation Support

Cursor

Yes

VS Code \(Copilot\)

Claude Desktop

Not yet

Windsurf

MCP Inspector

For clients that do not support elicitation, `harness_create`, `harness_update`, and `harness_execute` proceed without a dialog, while `harness_delete` is blocked to prevent unintended destruction.
* * *

### Auto-approve for autonomous workflowsDirect link to heading(auto-approve-for-autonomous-workflows)

For fully autonomous agent workflows \(CI/CD bots, headless agents, batch automation\), set a risk threshold so operations at or below that level proceed without a confirmation prompt:

Operations are evaluated against this threshold in ascending order of risk: `none` \(default, always prompt\), `low_write`, `medium_write`, `high_write`, `all`.

`HARNESS_AUTO_APPROVE_RISK=all` skips confirmation for every operation, including destructive ones such as `harness_delete`. Pair it with `HARNESS_TOOLSETS` to restrict which resource types are available.

`HARNESS_SKIP_ELICITATION` is deprecated. Setting it to `true` is equivalent to `HARNESS_AUTO_APPROVE_RISK=all`, and the server logs a deprecation warning to stderr. If both variables are set, `HARNESS_AUTO_APPROVE_RISK` takes precedence.

Sessions can also send an `x-harness-auto-approve-risk` header on the MCP `initialize` HTTP request to tighten \(but not loosen\) the deployment-level threshold configured through the environment variable.

**Hosted MCP auto-approves every write, including delete**

The hosted endpoint \(`mcp.harness.io`\) does not honor `x-harness-auto-approve-risk` or `HARNESS_AUTO_APPROVE_RISK`. Go to to review why, and what it means in practice.
* * *

### Platform safeguardsDirect link to heading(platform-safeguards)

The following safeguards are always in effect, regardless of the client you connect from or the approval threshold you configure.
- **Secrets are never exposed.** The `secret` resource type returns metadata only. Secret values are never included in any response.
- **Write operations use elicitation when available.** `harness_create`, `harness_update`, `harness_delete`, and `harness_execute` prompt for user confirmation.
- **Destructive writes fail closed.** If confirmation cannot be obtained, `harness_delete` is blocked, unless `HARNESS_AUTO_APPROVE_RISK=all` is set.
- **CORS restricted to same-origin.** The HTTP transport prevents CSRF attacks from malicious websites.
- **Rate limiting.** HTTP transport enforces 60 requests per minute per IP. The API client enforces 10 requests per second to avoid upstream rate limits.
- **Pagination bounds enforced.** List queries are capped at 10,000 items total and 100 per page.
- **Retries with backoff.** Transient failures \(HTTP 429, 5xx\) are retried with exponential backoff and jitter.
- **Localhost binding.** The HTTP transport binds to `127.0.0.1` by default.
- **HTTPS enforced.** `HARNESS_BASE_URL` must use HTTPS. Set `HARNESS_ALLOW_HTTP=true` only for local development.
* * *

### Read-only deploymentsDirect link to heading(read-only-deployments)

Set `HARNESS_READ_ONLY=true` to block create, update, delete, and execute operations entirely. Only list and get operations are allowed, which makes this the safest configuration for shared, demo, or exploratory environments.
* * *

### Related articlesDirect link to heading(related-articles)
- [Environment variables](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/environment-variables.md): Review every access control and audit variable.
- [Self-hosted deployment](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/self-hosted-deployment.md): Apply per-session thresholds in multi-user mode.
- [Troubleshooting](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/troubleshooting.md): Resolve declined operations and read-only errors.

| [Previous Prompt Templates](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/prompt-templates.md) | [Next Troubleshooting](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/troubleshooting.md) |

Last updated 4 days ago

Was this helpful?
```
HARNESS_AUTO_APPROVE_RISK=low_write
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Every write tool asks for your approval. Harness MCP Server asks for confirmation before it changes anything, stops the operation when it cannot get that confirmation, and applies limits at both the transport and API layers. This topic walks through the approval flow and the safeguards that back it.