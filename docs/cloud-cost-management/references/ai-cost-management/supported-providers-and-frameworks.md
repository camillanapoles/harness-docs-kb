---
title: "supported-providers-and-frameworks"
path: /cloud-cost-management/references/ai-cost-management/supported-providers-and-frameworks.md
depth: 3
in_degree: 9
out_degree: 6
images_b64: 0
---
### Next stepsDirect link to heading(next-steps)
- Go to [AI Cost Management Quickstart](../../../cloud-cost-management/new-to-cacm/ai-cost-management/quickstart.md) to connect a provider and see billed cost.
- Go to the [AI Cost Management Quickstart](../../../cloud-cost-management/new-to-cacm/ai-cost-management/quickstart.md) to instrument your application for trace attribution.
- Go to the [GenAI Span Attribute Reference](../../../cloud-cost-management/references/ai-cost-management/genai-span-attribute-reference.md) to review the attributes CACM reads from each span.
- Go to [AI Cost Troubleshooting](../../../cloud-cost-management/resources/ai-cost-troubleshooting.md) if data does not appear as expected.
- Go to the [AI Cost Management FAQ](../../../cloud-cost-management/resources/faq.md) to review common questions.

| [Previous GenAI Span Attribute Reference](../../../cloud-cost-management/references/ai-cost-management/genai-span-attribute-reference.md) | [Next Best Practices](../../../cloud-cost-management/references/best-practices.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Trace attribution needs OpenTelemetry traces with GenAI semantic conventions. The tables below show which model SDKs, gateways, and frameworks emit those attributes natively, and which are supported by the Harness instrumentation SDK.

Use this matrix to decide your setup path: if your stack already emits GenAI traces, route them to Harness; if not, add instrumentation. Go to [AI Cost Management Quickstart](../../../cloud-cost-management/new-to-cacm/ai-cost-management/quickstart.md) for the steps.

#### Model client SDKsDirect link to heading(model-client-sdks)

Used for LLM inference.

SDK

GenAI semconv export?

Support in Harness instrumentation SDK

OpenAI Python SDK

✅ Yes \(most mature\)

✅ Yes

Anthropic SDK

Google GenAI / Vertex SDK

AWS Bedrock

\(Contact [Harness Support](mailto:support@harness.io)\)

#### GatewaysDirect link to heading(gateways)

Gateway

LiteLLM

Envoy

❌ No

N/A

#### Agent Orchestration frameworksDirect link to heading(agent-orchestration-frameworks)

Framework

Google Agent Development Kit

✅ Native

OpenAI Agents SDK \("OpenAI ADK"\)

Anthropic Agents SDK

Microsoft Agent Framework \("Microsoft ADK"\)

✅ Native \(partial\)

Microsoft Semantic Kernel

✅ Native \(opt-in\)

AWS Strands Agents SDK

LangGraph / LangChain

⚠️ Not native

CrewAI

⚠️ Mixed

LlamaIndex

Pydantic AI

AutoGen / AG2

⚠️ Partial

Haystack

Smolagents

**FRAMEWORKS MARKED "NOT NATIVE" STILL WORK**

A framework that does not emit GenAI semantic conventions natively can still be instrumented. Use the OpenInference instrumentation or the LangSmith OTel export for LangChain and LangGraph, or the Harness SDK when the framework routes through LiteLLM. Go to [SDK Integrations](../../../cloud-cost-management/integrations/sdk-integrations.md) for per-framework steps.