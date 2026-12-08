---
title: "istio"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/istio.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 2.4.0 - 16^th^ SeptemberDirect link to heading(id-2.4.0-16th-september)

### UpdatesDirect link to heading(updates)

#### Request-only evaluationDirect link to heading(request-only-evaluation)

The agent can now evaluate policies during the request phase alone and close the stream early, rather than processing the response as well. When response inspection is not required, latency decreases and throughput increases.

#### Dynamic metadata support for tracer propertiesDirect link to heading(dynamic-metadata-support-for-tracer-properties)

The agent can now configure tracer properties from dynamic metadata in your Istio Envoy filter definitions. Contextual attributes, environment information, and custom routing metadata are propagated into the telemetry stream without static configuration.

| [Previous F5 HSL](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/f5-hsl.md) | [Next IIS](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/iis.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.