---
title: "iis"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/iis.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 1.5.0 - 14^th^ AugustDirect link to heading(id-1.5.0-14th-august)

### UpdatesDirect link to heading(updates)

#### Added configuration to skip blocking evaluation for internal requestsDirect link to heading(added-configuration-to-skip-blocking-evaluation-for-internal-requests)

The IIS Agent now skips blocking evaluation for internal requests by default, aligning its behavior with other Traceable agents. A new configuration option `TRACEABLE_BLOCKING_SKIP_INTERNAL_REQUEST` has been exposed to control this behavior. When set to 1 \(default\), internal requests bypass blocking evaluation entirely. This prevents legitimate internal traffic from being inadvertently blocked by security policies.
* * *

## 1.3.1 - 19^th^ JanuaryDirect link to heading(id-1.3.1-19th-january)

Traceable’s IIS agent 1.3.1 provides the following:

### UpdatesDirect link to heading(updates-1)

#### Libtraceable integration in 32-bit IIS agentDirect link to heading(libtraceable-integration-in-32-bit-iis-agent)

Adds support for IP-based inline blocking and sampling for customers.

#### Export logs from IIS agentDirect link to heading(export-logs-from-iis-agent)

Adds support for exporting logs from the IIS agent.

#### Specify the environment in IIS agent configurationDirect link to heading(specify-the-environment-in-iis-agent-configuration)

You can now configure the Traceable environment name directly in the IIS agent configuration, overriding the environment configured via the TPA install script.

#### Provide token to authenticate with TPADirect link to heading(provide-token-to-authenticate-with-tpa)

Adds support for providing a token for authenticating with the Traceable Platform Agent \(TPA\).

| [Previous Istio](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/istio.md) | [Next Kong Agent](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/kong-agent.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.