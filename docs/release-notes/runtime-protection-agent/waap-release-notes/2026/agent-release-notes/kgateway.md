---
title: "kgateway"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/kgateway.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 1.1.0 - 14^th^ AugustDirect link to heading(id-1.1.0-14th-august)

### UpdatesDirect link to heading(updates)

#### Added support for user-configured service and environment namesDirect link to heading(added-support-for-user-configured-service-and-environment-names)

The Kgateway agent now supports configuring custom service names and environment names for deployments. This allows you to define meaningful service and environment identifiers instead of relying on auto-detected defaults, ensuring traffic routed through the gateway is correctly attributed to the appropriate services and environments in the platform. This is particularly useful in deployments where a single Kgateway instance handles traffic for multiple backend services that need to be identified and tracked independently.

| [Previous Kong Agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/kong-agent.md) | [Next Lambda Runtime Extension](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/lambda-runtime-extension.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.