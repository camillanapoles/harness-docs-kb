---
title: "operations-overview"
path: /infrastructure-as-code-management/platform/iacm-pipelines/operations-overview.md
depth: 3
in_degree: 6
out_degree: 10
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **Harness account with IaCM enabled:** You need **Infrastructure as Code Management** under **Infrastructure** in Harness when it is entitled on your account. Go to [Getting started with Harness Platform](../../../harness-platform/new-to-harness-platform/get-started.md) to access or create a Harness account.
**CONTACT HARNESS SUPPORT**
If IaCM does not appear, go to [Get started with IaCM](../../../infrastructure-as-code-management/new-to-iacm/get-started.md), or contact your account administrator or [Harness Support](mailto:support@harness.io).
- **Pipeline permissions:** You need **View**, **Create/Edit**, and **Execute** for . Go to [RBAC in Harness](../../../harness-platform/use-harness-platform/platform-access-control.md) to review the permissions model, and go to [Manage roles](../../../harness-platform/use-harness-platform/platform-access-control/add-manage-roles.md) to assign a role that includes them.
- **Approval permissions \(for Approval step\):** Users who approve or reject plans need **Approve** permission for the relevant pipeline or stage. Go to to review the required permissions, and go to [Approvals in Harness](../../../harness-platform/use-harness-platform/approvals/approvals-tutorial.md) to configure the Approval step.
- **Existing provision pipeline:** You need a pipeline with an IaCM stage that includes **Plan** and **Apply** steps. Go to [Provision workspace](../../../infrastructure-as-code-management/platform/workspaces/provision-workspace.md) to create one.
* * *

## Available operationsDirect link to heading(available-operations)

Choose the operation that fits your workflow:

Operation

Use case

When to use

[**AI Blast Radius Agent**](../../../infrastructure-as-code-management/platform/iacm-pipelines/blast-radius-agent.md)

Score deployment risk and visualize resource dependencies from a Terraform or OpenTofu plan

When you want engineers and approvers to see a risk score, plain-language summary, and dependency graph before applying changes

**Approval step**

Review and approve infrastructure changes before applying them

When you need manual review of Terraform plan output, cost estimates, or policy evaluation before applying changes

**Queue step**

Serialize pipeline executions targeting the same workspace

When multiple pipelines or triggers could run concurrently against the same workspace, preventing state file conflicts

**Drift detection**

Identify manual changes made outside of your IaC workflow

When you want to detect resources created or modified directly in the cloud console instead of through code

**PR automation**

Automatically post Terraform plan output as pull request comments

When your team reviews infrastructure changes via GitHub, GitLab, or Bitbucket pull requests before merging
* * *

## Operation guidesDirect link to heading(operation-guides)

Select an operation to view the full guide:

**AI BLAST RADIUS AGENT**

The **AI Blast Radius Agent** step analyzes your Terraform or OpenTofu plan output and returns a 1–10 risk score, a plain-language summary of the main risk drivers, and an interactive resource dependency graph. Because it is a standalone pipeline step with dedicated configuration options, it has its own guide.

Go to [IaCM Blast Radius Agent](../../../infrastructure-as-code-management/platform/iacm-pipelines/blast-radius-agent.md) to add it to your pipeline.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Approval step times out after 60 minutes in Harness IaCM pipeline

The default approval timeout is 60 minutes. You can configure this in the approval step settings. If the step times out, the pipeline fails and you need to re-run it.

Permission denied when trying to approve or reject IaCM approval step

Ensure you have Approve permissions for the pipeline or stage. Contact your administrator to assign the required role, or go to the RBAC in Harness documentation to review required permissions.

IaCM approval step not showing plan details or resource changes

Verify that the Plan step completed successfully before the Approval step. Check the Plan step logs for errors. If the plan generated no changes, the approval may show empty resource lists.

Approval step shows incomplete cost estimation data

Cost estimation requires Infracost integration and depends on cloud provider API availability. Check that your workspace has cost estimation enabled and that the provider credentials are valid.

Queue step not preventing concurrent executions in IaCM pipeline

Verify that all pipelines targeting the same workspace use the exact same resource key. Check the Queue step configuration in each pipeline and ensure consistency.

Pipeline applies outdated plan after being queued

Place the Queue step before the Plan step, not between Plan and Apply. A queued pipeline may resume with an outdated plan if the Queue step is placed incorrectly.

Drift detection pipeline shows no drift but manual changes exist

Verify that the workspace state file is up to date. Run a plan-refresh-only operation first to sync the state, then run drift detection again.

PR automation not posting Terraform plan as comment in pull request

Check that the webhook trigger is configured correctly with the same connector as the workspace. For public repositories, add the HARNESS\_PASSWORD\_API environment variable with your git token.

IACM Blast Radius Agent step fails with a missing plan file error

The Blast Radius Agent step requires a Terraform or OpenTofu plan step to run immediately before it in the same IaCM stage. Add a plan step before the Blast Radius Agent step and re-run the pipeline.

AI Blast Radius Analysis banner does not appear on the Resources tab after the Blast Radius Agent step completes

Confirm that the AI Blast Radius Agent step completed without errors, then refresh the pipeline execution page. If the banner still does not appear, contact Harness Support.
* * *

## Next stepsDirect link to heading(next-steps)

You have reviewed the available IaCM pipeline operations. Choose the operations that fit your team's workflow and add them to your provision pipelines.
- Go to [IaCM Blast Radius Agent](../../../infrastructure-as-code-management/platform/iacm-pipelines/blast-radius-agent.md) to score deployment risk and visualize resource dependencies before you apply.
- Go to [Provision workspace](../../../infrastructure-as-code-management/platform/workspaces/provision-workspace.md) to create a provision pipeline.
- Go to [Default pipelines](../../../infrastructure-as-code-management/platform/iacm-pipelines/default-pipelines.md) to configure reusable pipeline templates.
- Go to [OPA policies](../../../infrastructure-as-code-management/platform/policy-and-governance/opa-workspace.md) to enforce governance rules during pipeline execution.
- Go to [CD integration](../../../infrastructure-as-code-management/platform/platform-integrations/cd-integration.md) to combine IaCM and CD stages in a single pipeline.

| [Previous Pipelines](../../../infrastructure-as-code-management/platform/iacm-pipelines.md) | [Next Default Pipelines](../../../infrastructure-as-code-management/platform/iacm-pipelines/default-pipelines.md) |

Last updated 27 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness IaCM pipelines support several operational features that help you manage infrastructure changes safely and efficiently. These operations integrate into your provision workflows to add approval gates, score deployment risk with AI analysis, detect configuration drift, automate pull request reviews, and prevent concurrent execution conflicts.

This guide covers the available pipeline operations and when to use each one.