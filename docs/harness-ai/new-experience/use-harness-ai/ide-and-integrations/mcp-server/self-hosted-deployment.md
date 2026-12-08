---
title: "1. Edit the Secret with your credentials <a href=\"#1-edit-the-secret-with-your-credentials\" id=\"1-edit-the-secret-with-your-credentials\"></a>"
path: /harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/self-hosted-deployment.md
depth: 5
in_degree: 5
out_degree: 3
images_b64: 0
---
# 1. Edit the Secret with your credentials <a href="#1-edit-the-secret-with-your-credentials" id="1-edit-the-secret-with-your-credentials"></a>
# k8s/secret.yaml: replace HARNESS_API_KEY and HARNESS_ACCOUNT_ID <a href="#k8ssecretyaml-replace-harnessapikey-and-harnessaccountid" id="k8ssecretyaml-replace-harnessapikey-and-harnessaccountid"></a>

# 2. Apply all manifests <a href="#2-apply-all-manifests" id="2-apply-all-manifests"></a>
kubectl apply -f k8s/

# 3. Verify the deployment <a href="#3-verify-the-deployment" id="3-verify-the-deployment"></a>
kubectl -n harness-mcp get pods

# 4. Port-forward for local testing <a href="#4-port-forward-for-local-testing" id="4-port-forward-for-local-testing"></a>
kubectl -n harness-mcp port-forward svc/harness-mcp-server 3000:80
curl http://localhost/health
```
You will receive two replicas, each with readiness and liveness probes, resource limits, and a non-root security context.
* * *

### Use MCP gatewaysDirect link to heading(use-mcp-gateways)

MCP gateways are reverse proxies that handle authentication, governance, tool routing, and observability in one place, and the server works with them. The server implements the standard MCP protocol over both stdio and HTTP transports, so it resides behind any MCP-compliant gateway.

Tested gateways include [Docker MCP Gateway](https://docs.docker.com/), [Portkey](https://portkey.ai/features/mcp), [LiteLLM](https://docs.litellm.ai/docs/mcp), [Envoy AI Gateway](https://aigateway.envoyproxy.io/), [Kong](https://developer.konghq.com/mcp/), and others. With a **stdio-based** gateway, you can stay on the default transport. With an **HTTP-based** gateway, you can start the server with `http` transport and point the gateway at the `/mcp` endpoint.
* * *

### HTTP transportDirect link to heading(http-transport)

In HTTP mode, the server exposes the following endpoints:

Endpoint

Method

Description

`/mcp`

`POST`

MCP JSON-RPC endpoint \(initialize and session requests\)

`GET`

SSE stream for server-initiated messages \(progress, elicitation\)

`DELETE`

Terminate an active MCP session

`OPTIONS`

CORS preflight

`/health`

Health check that returns `{ "status": "ok", "sessions": <count> }`

The HTTP transport runs in session-based mode. An `initialize` request creates a new MCP session, the server hands back an `mcp-session-id` header, and every request after that must carry the same header. Sessions that sit idle for 30 minutes are cleared out.
* * *

### Serve multiple usersDirect link to heading(serve-multiple-users)

On a shared HTTP deployment where each client authenticates as a different Harness user, set `HARNESS_MCP_MODE=multi-user`:
- Leave `HARNESS_API_KEY` out of the server config. In this mode, the server holds no Harness credentials of its own.
- Every session sends `x-harness-api-key` on the `initialize` request. Add `x-harness-account-id` when the API key does not embed an account segment.
- A session can also send `x-harness-org` and `x-harness-project` to set its default scope, and `x-harness-auto-approve-risk` to tighten the deployment-level auto-approve threshold.
- The Harness API key travels with every Harness API call in that session, so the audit trail in Harness points back to the real user.
- `HARNESS_MCP_AUTH_TOKEN` stands apart from session credentials and still gates the transport layer.
- Set `HARNESS_SEARCH_PROVIDER` to `remote` in this mode, since multi-user deployments do not support the `local` provider.
* * *

### Next stepsDirect link to heading(next-steps)
- [Environment variables](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/environment-variables.md): Configure host validation, bearer tokens, rate limits, and audit logging.
- [Approvals and safety](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/approvals-and-safety.md): Set read-only mode or a risk threshold for shared environments.
- [Harness Hosted MCP](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/hosted-mcp.md): Use the Harness-managed endpoint instead of self-hosting.

| [Previous Hosted MCP](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/hosted-mcp.md) | [Next Environment Variables](../../../../../harness-ai/new-experience/use-harness-ai/ide-and-integrations/mcp-server/environment-variables.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When more than one user or automation needs access, you can run Harness MCP Server as shared infrastructure. Docker and Kubernetes deployments both use **http** transport, which gives you session-based access, health checks, and per-session credentials.
* * *

### Run with DockerDirect link to heading(run-with-docker)

To run Harness MCP server with Docker, execute the following command in your terminal:

```
docker run --rm -p 3000:3000 \

-e HARNESS_API_KEY=pat.xxx.xxx.xxx \

harness-mcp-server
```
By default, the container runs in HTTP mode on port 3000 and includes a built-in health check.
* * *

### Deploy to KubernetesDirect link to heading(deploy-to-kubernetes)

To run Harness MCP server with Kubernetes, execute the following commands in your terminal:

```