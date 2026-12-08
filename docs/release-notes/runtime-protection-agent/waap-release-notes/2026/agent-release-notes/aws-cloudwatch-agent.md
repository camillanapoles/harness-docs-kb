---
title: "aws-cloudwatch-agent"
path: /release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/aws-cloudwatch-agent.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## 0.1.0 — 30^th^ OctoberDirect link to heading(id-0.1.0-30th-october)

### UpdatesDirect link to heading(updates)

#### Introducing the AWS CloudWatch agentDirect link to heading(introducing-the-aws-cloudwatch-agent)

This is the initial release of the AWS CloudWatch agent.

#### AgentCore supportDirect link to heading(agentcore-support)

Added support for AWS Bedrock AgentCore, so you can monitor agents built on Bedrock AgentCore in addition to standard Bedrock agents.

#### Streamlined deployment templatesDirect link to heading(streamlined-deployment-templates)

The Terraform and CloudFormation templates no longer install the bundled platform agent automatically, simplifying the deployment footprint. If you need it, install the platform agent separately.

#### AWS Bedrock discovery and data collectionDirect link to heading(aws-bedrock-discovery-and-data-collection)

Added support for discovering AWS Bedrock agents and collecting data from them, including CloudWatch log events.

#### Optional environment, token, and GUID parametersDirect link to heading(optional-environment-token-and-guid-parameters)

You can now optionally set environment name, token, and GUID parameters when configuring the agent.
* * *

### Resolved IssuesDirect link to heading(resolved-issues)

#### Scheduled jobs blocked on Amazon Linux 2023 with SELinux enforcingDirect link to heading(scheduled-jobs-blocked-on-amazon-linux-2023-with-selinux-enforcing)

On Amazon Linux 2023 with SELinux in enforcing mode, a scheduled cron file could be created with an incorrect security context, preventing the system cron daemon from reading it and interrupting automated log collection. The installer now restores the correct SELinux context so scheduled jobs run as expected.

#### CVE-2026-111497 fixDirect link to heading(cve-2026-111497-fix)

A fix for CVE-2026-111497 is included in this release.

| [Previous MuleSoft](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/mulesoftrn26.md) | [Next NGINX](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2026/agent-release-notes/nginxrn26.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.