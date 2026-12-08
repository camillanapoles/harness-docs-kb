---
title: "move-projects"
path: /harness-ai/use-harness-platform/organizations-and-projects/move-projects.md
depth: 3
in_degree: 2
out_degree: 8
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- .
- .
- .
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you move a project between organizations, make sure you have:
- **Appropriate permissions**: The `core_project_move` permission to move project from source project and `core_project_create` permission to create projects in destination organization. Go to [RBAC in Harness](../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md) to review roles.
- **Review of supported modules**: Confirm that your project uses only supported modules and entities. Go to to check compatibility.
- **Pre-move validation**: Review the pre-move checklist to understand what will break during the move. Go to [Pre-move validation checklist](../../../harness-ai/use-harness-platform/organizations-and-projects/move-projects/pre-move-guide.md) to prepare.
* * *

### What happens when you move a projectDirect link to heading(what-happens-when-you-move-a-project)

When you move a project from one organization to another, the following changes occur:

#### Entities move with the projectDirect link to heading(entities-move-with-the-project)

Entities from the \(such as pipelines, services, and environments\) move with the project to the destination organization.

#### Organization-level resources become inaccessibleDirect link to heading(organization-level-resources-become-inaccessible)

Resources scoped at the organization level \(connectors, secrets, templates, webhooks, and notifications\) become inaccessible after the move. You need to recreate these resources in the destination organization and update project references to point to the new resources. Go to [Pre-move validation checklist](../../../harness-ai/use-harness-platform/organizations-and-projects/move-projects/pre-move-guide.md) to review what will break.

#### Access control componentsDirect link to heading(access-control-components)
- **Organization-level RBAC components**: User groups and service accounts inherited from the organization level do not move with the project. You need to recreate them in the destination organization if your project needs them. Roles reused from the organization level also stay behind. Go to and [Hierarchical support for service accounts](../../../harness-ai/use-harness-platform/platform-access-control/heirarchichal-support-for-service-accounts.md) for details.
- **Project-level access control components**: Project-level access controls \(users, service accounts, user groups, role bindings, resource groups, and roles\) move with the project asynchronously. Users might temporarily lose access during the move.

#### Audit logsDirect link to heading(audit-logs)
- **Historical logs**: Audit logs from before the move stay in the source organization. They do not transfer with the project.
- **Broken links**: Links in old audit logs that point to the project will break because they still reference the old organization.
- **New logs**: After the move, new audit logs for the project appear in the destination organization.

Go to [Pre-move validation checklist](../../../harness-ai/use-harness-platform/organizations-and-projects/move-projects/pre-move-guide.md) and [Post-move remediation guide](../../../harness-ai/use-harness-platform/organizations-and-projects/move-projects/post-move-guide.md) for detailed validation and remediation steps.
* * *

### Supported modulesDirect link to heading(supported-modules)

Project moves are supported for the following Harness modules:
<details>
<summary>Menu</summary>

- [Artifact Registry](../../../artifact-registry/index.md): Full support.
- [Code Repository](../../../code-repository/2.0_/index.md): Full support.
- [Continuous Delivery and GitOps](../../../continuous-delivery/index.md): Supported except [GitOps](../../../continuous-delivery/use-gitops/get-started/harness-cd-git-ops-quickstart.md) and [Continuous Verification](../../../continuous-delivery/use-continuous-delivery/verify-deployments/verify-deployments-with-the-verify-step.md) entities.
- [Continuous Integration](../../../continuous-integration/index.md): Full support.
- [Database DevOps](../../../database-devops/index.md): Full support.
- [Internal Developer Portal](../../../internal-developer-portal/index.md): Supported except .
- [Platform](../../../harness-ai/new-to-harness-platform/overview.md): Full support.
- [Resilience Testing](../../../resilience-testing/index.md): Full support.
- [Security Test Orchestration](../../../security-testing-orchestration/index.md): Full support.
- [Software Supply Chain Assurance \(SCS\)](../../../software-supply-chain-assurance/index.md): Full support.

</details>


Go to [Harness entity reference](../../../harness-ai/use-harness-platform/references/harness-entity-reference.md) for details about all Harness entities.
* * *

### Related articlesDirect link to heading(related-articles)
- [Pre-move validation checklist](../../../harness-ai/use-harness-platform/organizations-and-projects/move-projects/pre-move-guide.md) - Check dependencies before moving a project.
- [Post-move remediation guide](../../../harness-ai/use-harness-platform/organizations-and-projects/move-projects/post-move-guide.md) - Fix issues after moving a project.
- [Create organizations and projects](../../../harness-ai/use-harness-platform/organizations-and-projects.md) - Manage organizations and projects in Harness.
- [RBAC in Harness](../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md) - Understand roles and permissions.

| [Previous Organizations & Projects](../../../harness-ai/use-harness-platform/organizations-and-projects.md) | [Next Pre-move validation checklist](../../../harness-ai/use-harness-platform/organizations-and-projects/move-projects/pre-move-guide.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness allows you to move a project from one organization to another within your account. This is useful when you need to transfer project ownership between teams or restructure your organization hierarchy.

This feature is currently in **closed beta** and available for select accounts only. Access is determined based on the currently .

**FEATURE AVAILABILITY**

This feature requires the `PL_PROJECT_MOVEMENT_ENABLED` feature flag. Contact [Harness Support](mailto:support@harness.io) to enable it.