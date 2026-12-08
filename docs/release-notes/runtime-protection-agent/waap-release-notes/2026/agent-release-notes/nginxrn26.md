---
title: "nginxrn26"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/nginxrn26.md
depth: 5
in_degree: 1
out_degree: 2
images_b64: 0
---
## 1.3.0 - 25^th^ NovemberDirect link to heading(id-1.3.0-25th-november)

### UpdatesDirect link to heading(updates)

#### Configurable export timeouts to the platform agentDirect link to heading(configurable-export-timeouts-to-the-platform-agent)

Export of traces, metrics, and logs to the Traceable Platform Agent \(TPA\) now supports two configurable timeouts in the `traceableai {}` block: `connection_timeout` \(100 ms, advisory\) and `timeout` \(500 ms\). If the TPA is slow or unreachable, the agent fails open so that request traffic is not blocked or delayed waiting on the export.

| [Previous AWS CloudWatch Agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/aws-cloudwatch-agent.md) | [Next 2025](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025.md) |

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.