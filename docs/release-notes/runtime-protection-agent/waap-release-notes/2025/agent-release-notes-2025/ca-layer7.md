---
title: "ca-layer7"
path: /release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/ca-layer7.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
## 0.2.1 — 17^th^ JanuaryDirect link to heading(id-0.2.1-17th-january)

0.2.1 release provides the following:

### UpdateDirect link to heading(update)
- **Removal of Payload Body Size Threshold Check**
The `attachment.diskThreshold` check introduced in version 0.2.0 has been removed. Instead, exception handling \(try-catch\) has been added to handle errors gracefully. With this change, payloads exceeding the previous threshold can now be captured if the required permissions are available.
* * *

## 0.2.0 — 7^th^ JanuaryDirect link to heading(id-0.2.0-7th-january)

The 0.2.0 release provides the following:

### UpdateDirect link to heading(update-1)

**Payload Body Capture Threshold**
- Bodies are now captured only if their size is less than the configured `attachment.diskThreshold` \(default: 1MB\).
- Layer7 will drop the body capture \(request and response\) if the payload exceeds this threshold.

| [Previous AWS API gateway](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/aws-api-gateway.md) | [Next Java](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/java.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.