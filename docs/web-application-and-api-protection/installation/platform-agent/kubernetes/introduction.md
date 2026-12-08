---
title: "introduction"
path: /web-application-and-api-protection/installation/platform-agent/kubernetes/introduction.md
depth: 4
in_degree: 6
out_degree: 5
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- Basic understanding of Kubernetes environment along with Kubernetes sidecar.
- A valid username and password are needed to log into Traceable Platform.
- Identify the namespaces which you want to monitor.
- You can install various traceable components using either the Helm charts or YAML files. Identify the one you would like to use.
- Traceable supports Kubernetes version 1.22.x and later.
- Traceable Platform agent runs only on Linux-based nodes in Kubernetes.
- View the Platform agent [release notes](../../../../release-notes/runtime-protection-agent/waap-release-notes/2023/agent-release-notes-2023/release-notes-platform-agent.md).

| [Previous Kubernetes](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes.md) | [Next Helm](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/helm.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Traceable's Platform agent is an agent that receives various information from different Tracing agents. The Platform agent is deployed between a Tracing agent and the Traceable Platform and works to collect data. It also works to classify data and redact it. The Platform agent makes sure that no sensitive information reaches the Traceable Platform. The Platform agent receives the blocking rule information from the Traceable Platform and further sends it to the instrumentation agent. Traceable components are typically deployed to their own namespace within a cluster. You can choose installation from the following methods:
- [Helm](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/helm.md)
- [YAML](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/yaml.md)
- [Terraform](../../../../web-application-and-api-protection/installation/platform-agent/kubernetes/terraform.md)