---
title: "release-notes-apigee"
path: /release-notes/runtime-protection-agent/waap-release-notes/2023/agent-release-notes-2023/release-notes-apigee.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
## 1.28.0 - 25th SeptemberDirect link to heading(id-1.28.0-25th-september)

Traceable's Apigee agent 1.28.0 is updated to always attach the Traceable policy on all the four flows.
* * *

## 1.27.0 - 12th JulyDirect link to heading(id-1.27.0-12th-july)

Traceable's Apigee agent 1.27.0 captures exit calls to backend from Apigee to support 3rd-party API capture. Note that you need to apply the policy on all the four flows, that is:
- PreProxy
- PreTarget
- PostTarget
- PostProxy

Exit call capture from Apigee to support 3rd-party API capture requires Traceable Platform agent 1.32.1 or later.
* * *

## 1.26.0 - 25th MayDirect link to heading(id-1.26.0-25th-may)

Traceable's Apigee agent 1.26.0 has the following updates:
- \*\*Streaming APIs \*\*- 1.26.0 release does not capture bodies on streaming APIs.
- \*\*Error response \*\*- 1.26.0 release supports capturing the error response if the error occurs in `PreFlow` itself.
- \*\*Empty headers \*\*- 1.26.0 release adds a check for empty headers and does not send null header values to Traceable Platform agent.

| [Previous Release Notes - eBPF](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2023/agent-release-notes-2023/release-notes-ebpf.md) | [Next Release Notes - Go agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2023/agent-release-notes-2023/release-notes-go-agent.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.