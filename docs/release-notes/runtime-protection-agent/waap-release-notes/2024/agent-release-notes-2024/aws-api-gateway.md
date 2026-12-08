---
title: "aws-api-gateway"
path: /release-notes/runtime-protection-agent/waap-release-notes/2024/agent-release-notes-2024/aws-api-gateway.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
## 2.3.1 — 30^th^ SeptemberDirect link to heading(id-2.3.1-30th-september)

### Resolved issueDirect link to heading(resolved-issue)
- 2.3.1 release resolves an issue in the CloudFormation template for ECS-based deployments. The fix addresses an unexpected behavior when both `AllowImagesFromECR` and `EnableLogging` are set to `false`.
* * *

## 2.3.0 — 25^th^ SeptemberDirect link to heading(id-2.3.0-25th-september)

### UpdateDirect link to heading(update)
- **ECS** — The 2.3.0 release introduces support for deploying AWS API Gateway with ECS using CloudFormation templates.
* * *

## 2.2.0 — 24^th^ SeptemberDirect link to heading(id-2.2.0-24th-september)

### Resolved issueDirect link to heading(resolved-issue-1)
- The 2.2.0 release resolves an issue where parallel calls to the Traceable Platform agent \(TPA\) were causing GoAgent to drop spans. This update ensures that spans are now reliably captured.
* * *

## 2.1.0 — 2^nd^ SeptemberDirect link to heading(id-2.1.0-2nd-september)

### UpdatesDirect link to heading(updates)
- **ECS** — The 2.1.0 release adds support for ECS-based deployment.
- **Platform agent version** — The 2.1.0 release makes the Traceable Platform agent version configurable in the CloudFormation template.
* * *

## 2.0.1 — 1^st^ AugustDirect link to heading(id-2.0.1-1st-august)

Traceable’s AWS API gateway 2.0.1 agent provides the following:

### Resolved issueDirect link to heading(resolved-issue-2)
- The 2.0.1 release resolves an issue where the Traceable Platform agent was not getting installed on the same VM for the CloudFormation template and Terraform.
* * *

## 2.0.0 — 15^th^ JulyDirect link to heading(id-2.0.0-15th-july)

Traceable’s AWS API gateway 2.0.0 agent provides the following:

### UpdateDirect link to heading(update-1)
- **Tarball** — The 2.0.0 release allows installing the Traceable agent using Tarball.

### Resolved issuesDirect link to heading(resolved-issues)
- The 2.0.0 release resolves the issue of inconsistent validation of API Gateway logging configurations when deploying resources across different regions using Terraform.
- The 2.0.0 release resolves an issue where the throttling wrapper malfunctioned.

| [Previous Azure APIM](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2024/agent-release-notes-2024/azure-apim.md) | [Next eBPF](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2024/agent-release-notes-2024/ebpf.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.