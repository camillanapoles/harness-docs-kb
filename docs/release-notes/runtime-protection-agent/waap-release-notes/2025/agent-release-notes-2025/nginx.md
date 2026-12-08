---
title: "nginx"
path: /release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/nginx.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
## 0.1.93 — 10^th^ AprilDirect link to heading(id-0.1.93-10th-april)

Traceable’s NGINX agent 0.1.93 provides the following:

### Resolved issueDirect link to heading(resolved-issue)

**Amazon Linux RPM Support:**

Fixed an issue that prevented the NGINX module from installing on Amazon Linux due to overly strict RPM dependencies.
* * *

## 0.1.91 — 17th MarchDirect link to heading(id-0.1.91-17th-march)

### UpdateDirect link to heading(update)

Traceable’s NGINX agent provides the following:
- **TLS Support for Config Poll Requests to TPA:**
The NGINX agent now supports **TLS encryption** for configuration polling requests to the Traceable Platform Agent \(TPA\), ensuring secure communication.

#### Configuration UpdatesDirect link to heading(configuration-updates)

To enable TLS for configuration polling, edit your `nginx.conf` file:

```
traceableai {
 .. other nginx configs
 cert_file <path/to/file>;
}
```
| [Previous Netlify](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/netlify.md) | [Next Platform agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/platform-agent.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.