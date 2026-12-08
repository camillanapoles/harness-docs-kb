---
title: "aws-api-gateway"
path: /release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/aws-api-gateway.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 0
---
## 2.5.3 — 22^nd^ SeptemberDirect link to heading(id-2.5.3-22nd-september)

Traceable’s AWS API gateway agent 2.5.3 provides the following:

### UpdatesDirect link to heading(updates)

#### Support for New Context Variables in Access Log ParsingDirect link to heading(support-for-new-context-variables-in-access-log-parsing)

Added support for additional context variables during access log parsing.

### Resolved IssuesDirect link to heading(resolved-issues)

#### Timestamp Alignment for SpansDirect link to heading(timestamp-alignment-for-spans)

Fixed an issue where the timestamp associated with captured spans reflected the time of ingestion into the platform instead of the actual time the request occurred at the API Gateway. Spans now correctly reflect the original request time, providing accurate timeline correlation across services.
* * *

## 2.5.2 — 15^th^ JulyDirect link to heading(id-2.5.2-15th-july)

Traceable’s AWS API gateway agent 2.5.2 provides the following:

### Resolved IssueDirect link to heading(resolved-issue)

#### Regression in accounts InputDirect link to heading(regression-in-accounts-input)

Fixed a regression that impacted the `accounts` input when the agent was configured to monitor every API Gateway.
* * *

## 2.5.1 — 4^th^ JulyDirect link to heading(id-2.5.1-4th-july)

Traceable’s AWS API gateway agent 2.5.1 provides the following:

### UpdateDirect link to heading(update)

#### Support for Direct Log Group Names and Custom Access Log FormatDirect link to heading(support-for-direct-log-group-names-and-custom-access-log-format)

This release introduces two new configuration options: `log_groups` and `access_log_format`, providing greater control over access logging.
- `log_groups`
Allows you to directly specify a list of CloudWatch log group names where traffic logs should be captured. This option is practical when you want to use explicit log group names instead of associating logs with API Gateway stages.
- `access_log_format`
Required when using the `log_groups` option. This setting defines the access log format used by API Gateway instances, allowing you to control the structure and content of access logs written to the specified log groups.
* * *

## 2.5.0 — 1^st^ JulyDirect link to heading(id-2.5.0-1st-july)

Traceable’s AWS API gateway agent 2.5.0 provides the following:

### UpdatesDirect link to heading(updates-1)

#### Upgraded AWS SDKDirect link to heading(upgraded-aws-sdk)

The AWS JavaScript SDK has been upgraded to version 3 to ensure compatibility with the latest AWS features and libraries.

#### Runtime and AMI UpdateDirect link to heading(runtime-and-ami-update)

The runtime has been updated to Node.js 22, and the default Amazon Machine Image \(AMI\) for EC2-based deployments is now Amazon Linux 2023 \(AL2023\).

#### Enhanced Access Log ParsingDirect link to heading(enhanced-access-log-parsing)

Support has been added for parsing access log entries that use single-quoted JSON strings, improving compatibility with different customer log formats.
* * *

## 2.4.1 — 7^th^ AprilDirect link to heading(id-2.4.1-7th-april)

Traceable’s AWS API gateway agent 2.4.1 provides the following:

### UpdatesDirect link to heading(updates-2)
- **Upgraded Terraform provider to version 0.6.0:**
The Terraform provider used in AWS API Gateway integration has been updated to v0.6.0. This version includes:
 - Fixes for lingering provider processes that were not terminating cleanly.
 - Support for the single-quoted `access_map` format for better compatibility.

### Resolved IssuesDirect link to heading(resolved-issues-1)
- **Fixed missing ECS task tags in CloudFormation ECS deployments:**
Resolved an issue where ECS tasks responsible for CloudWatch log scraping were not inheriting tags passed via CloudFormation. While ECS task definitions and services were correctly tagged, the individual tasks were not, impacting customers' ability to track costs accurately.
- **Fixed CloudFormation update failures due to invalid input:**
Updates to existing ECS-based deployments now handle malformed input \(for example, invalid `accounts` JSON\) more gracefully. Faulty inputs no longer block the entire stack update, helping reduce deployment friction and manual intervention in such scenarios.
* * *

## 2.4.0 — 26^th^ MarchDirect link to heading(id-2.4.0-26th-march)

Traceable’s AWS API gateway agent 2.4.0 provides the following:

### UpdateDirect link to heading(update-1)
- **Added support for configurable cron interval in ECS log polling:**
You can now configure the time interval \(in minutes\) at which the cron job runs to pull CloudWatch logs. This setting is available in both **Terraform** and **CloudFormation** templates.
 - **Terraform variable:** `cron_interval_mins`
 - **CloudFormation parameter:** `CronIntervalMins`
 - **Description:** Time interval \(in minutes\) at which the cron job is triggered.
 - **Default value:** `5`
This enhancement allows greater flexibility, particularly in non-production environments where a higher interval can help reduce infrastructure costs.
* * *

## 2.3.3 — 12^th^ FebruaryDirect link to heading(id-2.3.3-12th-february)

Traceable’s AWS API gateway agent 2.3.3 provides the following:

### Resolved IssueDirect link to heading(resolved-issue-1)
- **Fixed Terraform template failure due to** `local-exec` **block:**
Updated the Terraform template to resolve a failure caused by the use of a `local-exec` provisioner when generating and executing the user data script. The previous implementation caused script execution errors and plugin crashes during deployment. The new version uses a more robust approach to inject and execute user data without relying on `local-exec`, improving reliability across environments.
* * *

## 2.3.2 — 7^th^ JanuaryDirect link to heading(id-2.3.2-7th-january)

### Resolved issueDirect link to heading(resolved-issue-2)
- 2.3.2 release resolves an issue with the CloudFormation template for ECS deployment upgrades that caused the setup to be deleted during updates.

| [Previous Apigee](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/apigee.md) | [Next CA Layer7](../../../../../release-notes/runtime-protection-agent/waap-release-notes/2025/agent-release-notes-2025/ca-layer7.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.