---
title: "litellm-proxy"
path: /cloud-cost-management/integrations/sdk-integrations/open-source-sdks/litellm-proxy.md
depth: 4
in_degree: 3
out_degree: 7
images_b64: 0
---
### Instrument the LiteLLM proxyDirect link to heading(instrument-the-litellm-proxy)

[LiteLLM proxy](https://docs.litellm.ai/docs/observability/opentelemetry_integration) emits OTel traces for every LLM call via its `otel` callback.

Enable the callback in `config.yaml`:

```
litellm_settings:
 callbacks: ["otel"]
```
Set these environment variables on the proxy, then restart it:

```
export OTEL_EXPORTER="otlp_http"
export OTEL_ENDPOINT="https://app.harness.io/udp-ingest/otel/v1/traces"
export OTEL_HEADERS="Authorization=Bearer <YOUR_TOKEN>"
```
**LITELLM PROXY USES ITS OWN VARIABLE NAMES**

`OTEL_EXPORTER`, `OTEL_ENDPOINT`, and `OTEL_HEADERS` are LiteLLM-proxy-specific variable names, not the standard OpenTelemetry SDK variables \(`OTEL_EXPORTER_OTLP_ENDPOINT`, `OTEL_EXPORTER_OTLP_HEADERS`\) used for other integrations. Use these exact names only for the LiteLLM proxy.

**ALTERNATIVE CONFIGURATION WITH STANDARD OTEL VARIABLES**

Some LiteLLM proxy versions emit traces with the `otel` callback and the standard OpenTelemetry exporter variables instead of the proxy-specific names above. If traces do not appear with the variables above, enable the callback and use the standard variables instead:

Once the proxy restarts, every request routed through it emits traces to Harness.

**What this produces:**
- One span per LLM call routed through the proxy.
- Span attributes: `gen_ai.system`, `gen_ai.request.model`, token usage.
- Cost calculated from token counts and model pricing.

**PROXY INSTRUMENTATION COVERS ONLY PROXIED TRAFFIC**

This instruments the proxy, not the application code. If the application makes direct LLM calls that bypass the proxy, those calls do not appear in telemetry. Instrument those calls with the [Harness SDK](../../../../cloud-cost-management/integrations/sdk-integrations/harness-sdk.md).
* * *

### Verify traces in Cost ExplorerDirect link to heading(verify-traces-in-cost-explorer)
1. Send a request through the proxy so traces flow. They usually appear within a few minutes; allow up to about 20 minutes.
2. Go to **Cloud & AI Cost Management** > **Cost Explorer**.
3. Select the **AI Traces** view or group by **Service Name**, and find your service.
4. Select a service row to open the **Service Traces** drawer and inspect the span waterfall.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Supported Providers and Frameworks](../../../../cloud-cost-management/references/ai-cost-management/supported-providers-and-frameworks.md) to check native GenAI export support.
- Go to the [GenAI Span Attribute Reference](../../../../cloud-cost-management/references/ai-cost-management/genai-span-attribute-reference.md) to review the exact attributes CACM reads.
- Go to [AI Cost Troubleshooting](../../../../cloud-cost-management/resources/ai-cost-troubleshooting.md) if traces do not appear or show no cost.

| [Previous OpenAI Agents SDK](../../../../cloud-cost-management/integrations/sdk-integrations/open-source-sdks/openai-agents.md) | [Next Claude Code](../../../../cloud-cost-management/integrations/sdk-integrations/open-source-sdks/claude-code.md) |

Last updated 2 months ago

Was this helpful?
```
export OTEL_EXPORTER_OTLP_ENDPOINT=https://app.harness.io/udp-ingest/otel
export OTEL_EXPORTER_OTLP_HEADERS="Authorization=Bearer <YOUR_TOKEN>"
export OTEL_TRACES_EXPORTER=otlp
export OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

"LiteLLM" refers to two different products, and how you send its cost data to Harness depends on which one you run:
- **LiteLLM proxy:** A standalone server that routes LLM traffic for your applications. It has OpenTelemetry export built in, so you instrument the proxy once and every call routed through it emits a trace, with no application code changes. **This page covers the proxy.**
- **LiteLLM SDK:** The Python library called directly in application code \(`import litellm`\). There is no proxy to configure, so you instrument the library itself. Go to the to set it up. **This page does not cover the SDK.**

The proxy is configured the same way whether or not it was already exporting traces:

Your setup

What you do

The proxy already exports OpenTelemetry traces to another backend.

Enable the `otel` callback if it is not on already, then change the endpoint and headers to the Harness values in the setup .

The proxy does not export traces yet.

Enable the `otel` callback and set the Harness endpoint variables, as shown in the setup .

You call the LiteLLM **SDK** in Python \(`import litellm`\), not a proxy.

Go to the instead.

Before you start, generate an ingestion token and connect a provider. Go to the [AI Cost Management Quickstart](../../../../cloud-cost-management/new-to-cacm/ai-cost-management/quickstart.md) for those steps. Replace `<YOUR_TOKEN>` below with that token and adjust the endpoint for your Harness cluster.

**GENAI SEMANTIC CONVENTIONS REQUIRED**

Cost is calculated from OpenTelemetry traces with GenAI semantic conventions. Go to the [GenAI Span Attribute Reference](../../../../cloud-cost-management/references/ai-cost-management/genai-span-attribute-reference.md) to review the attributes CACM reads.