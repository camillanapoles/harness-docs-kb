---
title: "haproxyrn26"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/haproxyrn26.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 1.2.0 - 6^th^ NovemberDirect link to heading(id-1.2.0-6th-november)

### UpdatesDirect link to heading(updates)

#### Configurable path for the agent's local data fileDirect link to heading(configurable-path-for-the-agents-local-data-file)

The path to the agent's local data file can now be set through configuration, instead of always using the default location.

### Resolved IssuesDirect link to heading(resolved-issues)

#### Lua module naming collisionDirect link to heading(lua-module-naming-collision)

Renamed an internal Lua module that could collide, by filename, with a same-named module from other Lua-based software running in the same HAProxy instance. The collision could prevent the agent from loading correctly; it no longer occurs.
* * *

## 1.1.0 - 16^th^ SeptemberDirect link to heading(id-1.1.0-16th-september)

### Resolved IssuesDirect link to heading(resolved-issues-1)

#### Requests with an empty hostname headerDirect link to heading(requests-with-an-empty-hostname-header)

Fixed an issue where a request with an empty hostname header could crash the agent. Such requests are now handled gracefully.

#### URL reportingDirect link to heading(url-reporting)

URLs that were previously reported incompletely are now reported in full.

#### HTTPS scheme reportingDirect link to heading(https-scheme-reporting)

HTTPS requests are now correctly reported as HTTPS.

| [Previous Python Agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/python-agent.md) | [Next IBM DataPower](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/ibmdatapowerrn26.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.