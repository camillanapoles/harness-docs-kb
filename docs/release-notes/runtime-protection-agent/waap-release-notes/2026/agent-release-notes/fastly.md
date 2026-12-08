---
title: "fastly"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/fastly.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 1.2.1 — 6^th^ OctoberDirect link to heading(id-1.2.1-6th-october)

### Resolved IssuesDirect link to heading(resolved-issues)

#### Gzip-encoded response bodies could be corruptedDirect link to heading(gzip-encoded-response-bodies-could-be-corrupted)

When a response body was encoded with gzip, bytes within the compressed stream could be stripped out, corrupting the decompressed content. Gzip-encoded response bodies are now captured without modification, so compressed content is preserved intact.
* * *

## 1.2.0 - 4^th^ SeptemberDirect link to heading(id-1.2.0-4th-september)

### UpdatesDirect link to heading(updates)

#### Configurable egress request headersDirect link to heading(configurable-egress-request-headers)

You can now configure custom request headers to include on the calls the Fastly agent makes to the Traceable Platform Agent, giving you more control over how captured traffic is forwarded.
* * *

## 1.1.0 - 6^th^ AugustDirect link to heading(id-1.1.0-6th-august)

### UpdatesDirect link to heading(updates-1)

#### Environment and cache configuration supportDirect link to heading(environment-and-cache-configuration-support)

The policy now supports environment and cache configuration options, so you can tailor the agent's behavior to your deployment.

#### Custom headers on outbound requestsDirect link to heading(custom-headers-on-outbound-requests)

You can now add custom headers to the requests the agent sends to the Traceable Platform Agent.

#### Improved troubleshootingDirect link to heading(improved-troubleshooting)

Added debug support to the policy to make troubleshooting easier.
* * *

## 1.0.1 - 14^th^ MayDirect link to heading(id-1.0.1-14th-may)

### Resolved IssuesDirect link to heading(resolved-issues-1)

#### Compatibility with Fastly Config Store naming rulesDirect link to heading(compatibility-with-fastly-config-store-naming-rules)

Resolved an issue caused by a Fastly Config Store naming change that disallows spaces and hyphens in store names. Configuration now works correctly with the updated naming rules.

| [Previous Cloudfront Lambda@Edge](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/cloudfront-lambda-edge.md) | [Next F5 HSL](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/f5-hsl.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.