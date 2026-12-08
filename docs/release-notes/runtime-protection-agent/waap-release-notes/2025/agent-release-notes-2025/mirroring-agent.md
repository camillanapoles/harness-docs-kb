---
title: "mirroring-agent"
path: /release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/mirroring-agent.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
## 1.7.2 — 17^th^ NovemberDirect link to heading(id-1.7.2-17th-november)

Traceable’s mirroring agent 1.7.2 has the following update:

### UpdatesDirect link to heading(updates)

#### Upgrade to Go 1.25 with FIPS Mode EnabledDirect link to heading(upgrade-to-go-1.25-with-fips-mode-enabled)

Upgraded the agent to Go 1.25 and enabled the environment variable `GODEBUG=fips140=on` by default in the Dockerfile to support FIPS-compliant builds.
* * *

## 1.7.1 — 12^th^ SeptemberDirect link to heading(id-1.7.1-12th-september)

Traceable’s mirroring agent 1.7.1 has the following update:

### Resolved IssuesDirect link to heading(resolved-issues)

#### Incorrect Span DurationDirect link to heading(incorrect-span-duration)

Fixed an issue where the duration shown in spans emitted by the mirroring agent was inaccurate.

#### HTTP/2 Parsing ErrorDirect link to heading(http-2-parsing-error)

Resolved a parsing issue that occurred when handling HTTP/2 traffic, improving compatibility and stability.
* * *

## 1.7.0 — 14^th^ JulyDirect link to heading(id-1.7.0-14th-july)

Traceable’s mirroring agent 1.7.0 addresses a few internal issues to enhance the agent's functionality.
* * *

## 1.6.2 — 27^th^ JuneDirect link to heading(id-1.6.2-27th-june)

Traceable’s mirroring agent 1.6.2 addresses a few internal issues to enhance the agent's functionality.
* * *

## 1.6.1 — 9^th^ JuneDirect link to heading(id-1.6.1-9th-june)

Traceable’s mirroring agent 1.6.1 addresses a few internal issues to enhance the agent's functionality.
* * *

## 1.6.0 — 23^rd^ MayDirect link to heading(id-1.6.0-23rd-may)

### UpdateDirect link to heading(update)
- Added support for the **HTTP/2** protocol in mirrored traffic replay.
* * *

## 1.5.1 — 12^th^ JanuaryDirect link to heading(id-1.5.1-12th-january)

### UpdateDirect link to heading(update-1)
- **Service Name Support**: The 1.5.1 release supports cases where a packet-forwarder forwards the service name, ensuring accurate service identification in mirrored traffic.

| [Previous IBM](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/ibm.md) | [Next Mulesoft](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/mulesoft.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.