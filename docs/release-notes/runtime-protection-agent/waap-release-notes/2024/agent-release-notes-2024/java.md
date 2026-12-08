---
title: "java"
path: /release-notes/runtime-protection-agent/waap-release-notes/2024/agent-release-notes-2024/java.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
## 1.1.14 — 4^th^ DecemberDirect link to heading(id-1.1.14-4th-december)

Traceable’s Java agent 1.1.14 provides the following:

### UpdateDirect link to heading(update)
- **Upgraded** `libtraceable` **Version:** The Java agent now includes the latest version of `libtraceable`, ensuring deprecated modules are removed for improved performance and compatibility.

### Resolved issueDirect link to heading(resolved-issue)
- **Metrics Flooding Logs:** The 1.1.14 release resolves an issue where certain high-cardinality metrics flooded logs.
* * *

## 1.1.13 — 24th SeptemberDirect link to heading(id-1.1.13-24th-september)

### Resolved issuesDirect link to heading(resolved-issues)
- The 1.1.13 release resolves an issue with gzip bodies in HTTP clients.
- The 1.1.13 release resolves an issue with metrics with high cardinality flooding logs.
* * *

## 1.1.12 — 10^th^ JulyDirect link to heading(id-1.1.12-10th-july)

### Resolved issueDirect link to heading(resolved-issue-1)
- The 1.1.12 release resolves the verifyError on some Spring applications.
* * *

## 1.1.10 — 18^th^ JuneDirect link to heading(id-1.1.10-18th-june)

Traceable’s Java agent 1.1.10 has the following:

### UpdatesDirect link to heading(updates)
- **Servlet 5.0** — The 1.1.10 release adds support for Servlet 5.0.
* * *

## 1.1.9 — 11^th^ JuneDirect link to heading(id-1.1.9-11th-june)

Traceable’s Java agent 1.1.9 is deprecated.
* * *

## 1.1.8 — 22^nd^ AprilDirect link to heading(id-1.1.8-22nd-april)

Traceable’s Java agent 1.1.8 has the following:

### UpdatesDirect link to heading(updates-1)
- **OTEL version** — The 1.1.8 release upgrades the OTEL version to 1.33.0.
- **HyperTrace version** — The 1.1.8 release upgrades the HyperTrace version to 1.3.12
- **Logging** — The 1.1.8 release makes the logging configuration consistent across config files, environment variables, and system properties. For logging configuration, see in the Java agent topic.

### Resolved issuesDirect link to heading(resolved-issues-1)
- **Blocking** — The 1.1.8 release resolves an issue with blocking any body for frameworks using BufferedReader to read the request body.
- **Vert.x client**—The 1.1.8 release resolves an issue with data capture on the Vert.x client when streaming data is present.

## 1.1.7 - 27^th^ FebruaryDirect link to heading(id-1.1.7-27th-february)

Traceable’s Java agent 1.1.7 has the following updates:
- **Status code and response message** - The 1.1.7 release supports custom blocking status code and response message. For more information, see in the Java topic.
- **File logging options** - The 1.1.7 release provides new file logging options. For more information, see in the Java topic.
- **Statistics in logs**—The 1.1.7 release provides new options for printing metrics and statistics in log files. For more information, see in the Java topic.

| [Previous IIS](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2024/agent-release-notes-2024/iis.md) | [Next Mulesoft agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2024/agent-release-notes-2024/mulesoft-agent.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.