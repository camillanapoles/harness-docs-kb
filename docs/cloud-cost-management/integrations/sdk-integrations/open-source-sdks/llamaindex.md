---
title: "llamaindex"
path: /cloud-cost-management/integrations/sdk-integrations/open-source-sdks/llamaindex.md
depth: 4
in_degree: 3
out_degree: 6
images_b64: 0
---
### Instrument LlamaIndexDirect link to heading(instrument-llamaindex)

LlamaIndex has [built-in OpenTelemetry support](https://docs.llamaindex.ai/en/stable/module_guides/observability/observability/). Use the [OpenInference LlamaIndex instrumentation](https://github.com/Arize-ai/openinference/tree/main/python/instrumentation/openinference-instrumentation-llama-index) to export traces to Harness.

Install the instrumentation library:

```
pip install openinference-instrumentation-llama-index \

 opentelemetry-sdk opentelemetry-exporter-otlp
```
Configure the OpenTelemetry exporter once at application startup, then add the framework instrumentor:

```python
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from openinference.instrumentation.llama_index import LlamaIndexInstrumentor

provider = TracerProvider()
provider.add_span_processor(
  BatchSpanProcessor(
    OTLPSpanExporter(
      endpoint="https://app.harness.io/udp-ingest/otel/v1/traces",
      headers={"Authorization": "Bearer <YOUR_TOKEN>"},
    )
  )
)
trace.set_tracer_provider(provider)

LlamaIndexInstrumentor().instrument(tracer_provider=provider)
```
**What this produces:**
- One trace per LlamaIndex query or agent invocation.
- Nested spans for retrieval, LLM calls, and post-processing.
- GenAI semantic conventions on LLM spans.
- Cost calculated from token counts.
* * *

### Reduce trace data volumeDirect link to heading(reduce-trace-data-volume)

Large payloads and over-instrumentation inflate span volume and storage cost. To keep trace data manageable in high-traffic production:
- **Scope instrumentation to LLM calls:** Instrument the model calls that carry cost, not every function in the application.
- **Sample a percentage of traces:** Export a representative sample rather than every trace.
* * *

### Verify traces in Cost ExplorerDirect link to heading(verify-traces-in-cost-explorer)
1. Run the application so traces flow. They usually appear within a few minutes; allow up to about 20 minutes.
2. Go to **Cloud & AI Cost Management** > **Cost Explorer**.
3. Select the **AI Traces** view or group by **Service Name**, and find your service.
4. Select a service row to open the **Service Traces** drawer and inspect the span waterfall.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Supported Providers and Frameworks](../../../../cloud-cost-management/references/ai-cost-management/supported-providers-and-frameworks.md) to check native GenAI export support.
- Go to the [GenAI Span Attribute Reference](../../../../cloud-cost-management/references/ai-cost-management/genai-span-attribute-reference.md) to review the exact attributes CACM reads.
- Go to [AI Cost Troubleshooting](../../../../cloud-cost-management/resources/ai-cost-troubleshooting.md) if traces do not appear or show no cost.

| [Previous LangChain / LangGraph](../../../../cloud-cost-management/integrations/sdk-integrations/open-source-sdks/langchain.md) | [Next Google ADK](../../../../cloud-cost-management/integrations/sdk-integrations/open-source-sdks/google-adk.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use this integration for LlamaIndex applications. Add the OpenInference LlamaIndex instrumentation and point it at Harness. This is a code-based integration, because LlamaIndex has no external tracing service to route from. The instrumentation captures the full workflow: retrieval, LLM calls, and post-processing, not just the LLM call.

Before you start, generate an ingestion token and connect a provider. Go to the [AI Cost Management Quickstart](../../../../cloud-cost-management/new-to-cacm/ai-cost-management/quickstart.md) for those steps. Replace `<YOUR_TOKEN>` below with that token and adjust the endpoint for your Harness cluster.

**GENAI SEMANTIC CONVENTIONS REQUIRED**

Cost is calculated from OpenTelemetry traces with GenAI semantic conventions. Go to the [GenAI Span Attribute Reference](../../../../cloud-cost-management/references/ai-cost-management/genai-span-attribute-reference.md) to review the attributes CACM reads.