---
title: "net"
path: /release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/net.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
## 1.4.0 —7^th^ JulyDirect link to heading(id-1.4.0-7th-july)

Traceable’s .NET agent release 1.4.0 provides the following:

### UpdatesDirect link to heading(updates)

#### Updated obsolete instrumentation methods for Azure FunctionsDirect link to heading(updated-obsolete-instrumentation-methods-for-azure-functions)

Replaced deprecated agent initialization logic with a redesigned implementation that supports broader capabilities, especially for Azure Functions.

#### Add sampling supportDirect link to heading(add-sampling-support)

Introduced support for sampling, allowing selective capture of requests. This is currently supported only on systems where blocking is enabled.

#### Use port 5442 of TPA by default for reporting and remote connectionDirect link to heading(use-port-5442-of-tpa-by-default-for-reporting-and-remote-connection)

The agent now defaults to using port `5442` for all communication with the Traceable Platform Agent \(TPA\), including reporting and remote configuration.

### Resolved IssuesDirect link to heading(resolved-issues)

#### Fix client IP captureDirect link to heading(fix-client-ip-capture)

Resolved an issue where the agent failed to capture the client IP address in certain configurations correctly.
* * *

## 1.3.0 — 20^th^ MayDirect link to heading(id-1.3.0-20th-may)

Traceable’s .NET agent release 1.3.0 provides the following:

### UpdatesDirect link to heading(updates-1)
- Added support for .NET 9.
- Introduced support for automatic instrumentation in Azure App Service and Azure Functions through Site Extensions, simplifying deployment in Azure environments.

### Resolved IssueDirect link to heading(resolved-issue)
- Resolved an issue where the response body capture was not configurable as intended.
* * *

## 1.2.0 — 14th AprilDirect link to heading(id-1.2.0-14th-april)

Traceable’s .NET agent 1.2.0 provides the following:

### UpdatesDirect link to heading(updates-2)

#### Support for ASP.NET CoreDirect link to heading(support-for-asp.net-core)

Added official support for ASP.NET Core applications, enabling full observability and tracing for modern .NET web apps.

### Resolved IssuesDirect link to heading(resolved-issues-1)

#### Incomplete Request Body CaptureDirect link to heading(incomplete-request-body-capture)

Fixed an issue where request bodies were not fully captured. This led to malformed JSON payloads, which were subsequently dropped by the Traceable Platform Agent \(TPA\). The agent now captures complete request bodies as expected.

| [Previous Mulesoft](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/mulesoft.md) | [Next Netlify](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/netlify.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.