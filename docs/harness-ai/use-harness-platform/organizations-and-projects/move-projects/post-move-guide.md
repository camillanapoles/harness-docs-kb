---
title: "post-move-guide"
path: /harness-ai/use-harness-platform/organizations-and-projects/move-projects/post-move-guide.md
depth: 4
in_degree: 4
out_degree: 6
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
- .
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you start fixing issues after a project move, make sure:
- **The project move completed successfully**: Verify the project appears in the destination organization.
- **You have appropriate permissions**: You need permissions in the destination organization to create connectors, secrets, templates, and configure access controls. Go to [RBAC in Harness](../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md) to review roles.
- **You have the pre-move inventory**: Reference the list of organization-level resources you documented before the move. Go to [Pre-move validation checklist](../../../../harness-ai/use-harness-platform/organizations-and-projects/move-projects/pre-move-guide.md) for details.
* * *

### Fix issues after moving a projectDirect link to heading(fix-issues-after-moving-a-project)

After the move completes, review the following resources and make any necessary updates. This list covers common issues, but you might need to take additional steps depending on your project setup.

#### PipelinesDirect link to heading(pipelines)
- **Test pipelines**: Run all pipelines to find broken references.
- **Update references**: Point pipeline references to connectors and secrets in the destination organization.
- **Recreate templates**: Recreate any organization-level templates in the destination organization.
- **Update identifiers**: Update YAML files that have hardcoded `orgIdentifier` values to match the new organization.
- **Fix pipeline chaining**: Update pipeline chaining references if you also moved the child pipelines.

**PIPELINES USING TERRAFORM MIGHT FAIL**

If a pipeline that uses Terraform fails after the move, re-run it. Failures can happen if the pipeline was running when the move started and it cannot access files from the Terraform Plan step. These files include the inherited plan, exported JSON plan, and exported human-readable plan. Go to , , and for details.

The same issue affects Terragrunt pipelines, except Terragrunt does not use the exported JSON or human-readable plans.

#### Connectors and secretsDirect link to heading(connectors-and-secrets)

Recreate organization-level connectors and secrets in the destination organization if your project needs them.

#### Services and environmentsDirect link to heading(services-and-environments)
- **Update service resources**: Update service manifest sources and artifact sources that reference connectors from the old organization.
- **Update environment configuration**: Update environment configuration files and connection strings as needed.
- **Recreate overrides and infrastructure**: Recreate service overrides and infrastructure definitions that referenced organization-level resources.

#### Notifications and webhooksDirect link to heading(notifications-and-webhooks)
- **Update notification rules**: Update notification rules that reference channels from the old organization.
- **Recreate webhook configurations**: Recreate webhook configurations using connectors and secrets from the destination organization.
- **Test custom triggers**: Test and update custom webhook triggers.

#### Access controlDirect link to heading(access-control)

Create organization-level RBAC components and assign role bindings to make sure users and service accounts still have the access they need.

#### Monitored servicesDirect link to heading(monitored-services)

Update monitored services that still reference resources from the old organization.

#### Policy managementDirect link to heading(policy-management)
- **Review policy sets**: Check all policy sets in the moved project for references to organization-level policies.
- **Recreate policies**: Recreate organization-level policies in the destination organization if your policy sets need them.
- **Update references**: Update policy sets to reference policies from the destination organization.
- **Verify policy evaluations**: Test that all policy evaluations still work correctly.

#### Update bookmarks and URLsDirect link to heading(update-bookmarks-and-urls)

Update any bookmarks, saved URLs, and runbooks that reference the old organization path.
* * *

### Related articlesDirect link to heading(related-articles)
- [Pre-move validation checklist](../../../../harness-ai/use-harness-platform/organizations-and-projects/move-projects/pre-move-guide.md) - Check dependencies before moving a project.
- [Create organizations and projects](../../../../harness-ai/use-harness-platform/organizations-and-projects.md) - Manage organizations and projects in Harness.
- [RBAC in Harness](../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md) - Understand roles and permissions.
- [Pipeline chaining](../../../../harness-ai/use-harness-platform/pipelines/pipeline-chaining.md) - Configure pipeline chaining.

| [Previous Steps to move a project](../../../../harness-ai/use-harness-platform/organizations-and-projects/move-projects/move-projects-across-organization.md) | [Next Platform Access Control](../../../../harness-ai/use-harness-platform/platform-access-control.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

After moving a project from one organization to another, you need to fix broken references and recreate organization-level resources in the destination organization. This guide walks you through the remediation steps.