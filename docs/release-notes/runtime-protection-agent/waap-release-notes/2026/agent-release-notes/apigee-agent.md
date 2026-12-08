---
title: "apigee-agent"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/apigee-agent.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 1.37.4 - 16^th^ JuneDirect link to heading(id-1.37.4-16th-june)

### Resolved IssuesDirect link to heading(resolved-issues)

#### Resolved custom attributes not captured in PreFlows or included in blocked spansDirect link to heading(resolved-custom-attributes-not-captured-in-preflows-or-included-in-blocked-spans)

Resolved an issue where custom attributes configured in Apigee were not being captured during PreFlow execution and were not included in blocked request spans.

Custom attributes are now correctly captured and sent to the Traceable platform regardless of whether the request is blocked, ensuring complete span data for security analysis and observability.
* * *

## 1.37.3 - 12^th^ MayDirect link to heading(id-1.37.3-12th-may)

This release includes internal improvements.
* * *

## 1.37.2 - 2^nd^ MayDirect link to heading(id-1.37.2-2nd-may)

### Resolved IssuesDirect link to heading(resolved-issues-1)

#### Resolved fail-open behavior in blocking policyDirect link to heading(resolved-fail-open-behavior-in-blocking-policy)

Resolved an issue with the Apigee blocking policy to ensure it behaves correctly in fail-open mode.

When the blocking policy encounters an error or is unable to reach the Traceable platform, it now fails open, allowing traffic to pass through rather than blocking requests. This prevents service disruptions when the policy cannot complete its evaluation.
* * *

## 1.37.1 - 14^th^ AprilDirect link to heading(id-1.37.1-14th-april)

### UpdatesDirect link to heading(updates)

#### Configurable header export using prefix string matchesDirect link to heading(configurable-header-export-using-prefix-string-matches)

The Apigee agent now supports configuring which headers are exported using prefix string matches.

Previously, the header export behavior was fixed. You can now specify prefix strings to control which request and response headers are included in exported data, giving you finer-grained control over what is captured and sent to the Traceable platform.

| [Previous Traceable Mirroring Agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/traceable-mirroring-agent.md) | [Next Akamai Edgeworker](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/akamai-edgeworker.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.