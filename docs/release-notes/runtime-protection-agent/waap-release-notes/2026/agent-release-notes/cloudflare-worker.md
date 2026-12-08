---
title: "cloudflare-worker"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/cloudflare-worker.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 2.9.0 - 16^th^ SeptemberDirect link to heading(id-2.9.0-16th-september)

### UpdatesDirect link to heading(updates)

#### Internal improvementsDirect link to heading(internal-improvements)

This release includes internal improvements and maintenance updates. Upgrading to the latest version is recommended.
* * *

## 2.8.0 - 28^th^ AugustDirect link to heading(id-2.8.0-28th-august)

### UpdatesDirect link to heading(updates-1)

#### Control which responses skip payload captureDirect link to heading(control-which-responses-skip-payload-capture)

Added a `no_payload_response_headers` option that lets you specify response headers for which payload capture is skipped, giving you finer control over what the worker captures.

### Resolved IssueDirect link to heading(resolved-issue)

#### Fixed out-of-memory errors on large payloadsDirect link to heading(fixed-out-of-memory-errors-on-large-payloads)

Resolved an issue where processing large payloads could cause the worker to run out of memory.

| [Previous Akamai Edgeworker](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/akamai-edgeworker.md) | [Next Cloudfront Lambda@Edge](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/cloudfront-lambda-edge.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.