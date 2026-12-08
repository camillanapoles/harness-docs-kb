---
title: "lambda-runtime-extension"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/lambda-runtime-extension.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 1.13.0 - 16^th^ SeptemberDirect link to heading(id-1.13.0-16th-september)

### UpdatesDirect link to heading(updates)

#### Shutdown reason loggingDirect link to heading(shutdown-reason-logging)

The extension now logs the explicit shutdown reason it receives from the AWS Lambda runtime. This gives you deeper visibility and makes it easier to troubleshoot when a function terminates or times out unexpectedly.

### Resolved IssuesDirect link to heading(resolved-issues)

#### Fixed a race condition during shutdownDirect link to heading(fixed-a-race-condition-during-shutdown)

Resolved a potential race condition in the extension's shutdown sequence, so the extension now terminates gracefully and flushes all outstanding logs and telemetry before exiting.

| [Previous Kgateway](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/kgateway.md) | [Next Netlify Edge Function](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/netlify-edge-function.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.