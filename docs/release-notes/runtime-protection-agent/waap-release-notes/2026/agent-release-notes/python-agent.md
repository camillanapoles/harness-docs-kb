---
title: "python-agent"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/python-agent.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 2.3.1 — 5^th^ OctoberDirect link to heading(id-2.3.1-5th-october)

### UpdatesDirect link to heading(updates)

#### Harness SDK and Python agent now install as separate packagesDirect link to heading(harness-sdk-and-python-agent-now-install-as-separate-packages)

The Python agent's instrumentation now installs as two separate packages: a shared Harness SDK and the Python agent itself. Install both packages together to use the Python agent going forward.

#### Instrumentation support for LiteLLMDirect link to heading(instrumentation-support-for-litellm)

Added instrumentation support for the LiteLLM SDK, covering chat completions, embeddings, streaming responses, and multi-provider routing.

#### Instrumentation support for MCP tool callsDirect link to heading(instrumentation-support-for-mcp-tool-calls)

Added instrumentation support for Model Context Protocol \(MCP\) tool calls, capturing tool invocations along with their arguments and results.

#### Instrumentation support for httpxDirect link to heading(instrumentation-support-for-httpx)

Added instrumentation support for the httpx HTTP client, covering both synchronous and asynchronous requests.

#### Instrumentation support for Anthropic and OpenAI SDKsDirect link to heading(instrumentation-support-for-anthropic-and-openai-sdks)

Added instrumentation support for the Anthropic and OpenAI SDKs, covering chat completions, streaming responses, and embeddings.

### Resolved IssuesDirect link to heading(resolved-issues)

#### Streaming gRPC responses were not instrumentedDirect link to heading(streaming-grpc-responses-were-not-instrumented)

Server-streaming gRPC responses were neither captured nor evaluated by agent controls. Streaming responses are now instrumented end-to-end without interrupting the stream.

| [Previous Packet Forwarder](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/packet-forwarder.md) | [Next HAProxy Agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/haproxyrn26.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.