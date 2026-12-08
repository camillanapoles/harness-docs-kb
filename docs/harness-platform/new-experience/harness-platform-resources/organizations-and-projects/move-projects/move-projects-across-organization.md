---
title: "move-projects-across-organization"
path: /harness-platform/new-experience/harness-platform-resources/organizations-and-projects/move-projects/move-projects-across-organization.md
depth: 5
in_degree: 2
out_degree: 3
images_b64: 0
---
### Feature availabilityDirect link to heading(feature-availability)
- This feature is currently in **closed beta**, and is available for select accounts only. The access is determined based on the currently .
- This feature requires the `PL_PROJECT_MOVEMENT_ENABLED` feature flag. Contact [Harness support](mailto:support@harness.io) to enable it.
* * *

### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this page, you will understand how to:
- Move a project from source to destination.
- Verify the project in its new organization.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you move a project across organizations, ensure you have the following:
- **Create and move project permissions**: `core_project_create` and `core_project_move` permissions on the source and destination projects. Go to [RBAC in Harness](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md) to understand how permissions are assigned through roles.
- **Pre-move validation**: Complete the checks in the [pre-move guide](../../../../../harness-platform/new-experience/harness-platform-resources/organizations-and-projects/move-projects/pre-move-and-post-move-guide.md) to understand which entities may break after the move.
* * *

### Move a project across organizationsDirect link to heading(move-a-project-across-organizations)

Follow these steps to move a project from one organization to another:

#### Step 1: Select a project to moveDirect link to heading(step-1-select-a-project-to-move)
1. Go to one of the following:
  - **Project overview page**: `https://app.harness.io/ng/account/<ACCOUNT_ID>/all/orgs/<ORGANIZATION_ID>/projects/<PROJECT_ID>/overview`
  - **Projects listing page**: `https://app.harness.io/ng/account/<ACCOUNT_ID>/all/orgs/<ORGANIZATION_ID>/projects`
2. On the **Projects** page, select the **⋮** \(more options\) icon. The location depends on which page you are on:
  - On the project overview page, select the **⋮** icon in the top right corner.
  - On the projects listing page, select the **⋮** icon next to the project you want to move.
3. Select **Move Project**.

#### Step 2: Select destination organizationDirect link to heading(step-2-select-destination-organization)
1. In the Move Project pop-up window, review the warning about potential impacts and the list of entities that may break after the move. This list is not exhaustive. Manually check the entities to understand the full scope of impact.
If needed, view details and select each referenced entity type to explore further.
2. Select the destination organization from the dropdown menu where you want to move the project.
3. Select **Move Project** to proceed.

#### Step 3: Confirm the moveDirect link to heading(step-3-confirm-the-move)
1. Review the confirmation dialog showing potential impacts. Type the **Project identifier** to confirm the move.
2. Select **Confirm Move**.

After you confirm, Harness moves the project to the destination organization. All project-level access control components \(users, service accounts, user groups, role bindings, resource groups, and roles\) are moved asynchronously in the background, which may take some time to complete.

After the move completes, you are redirected to the project overview page. The project now appears within the new organization. A banner appears stating: **This project was recently moved from another organization. Some entities may reference resources that no longer exist.**
* * *

### Next stepsDirect link to heading(next-steps)

Follow the guide to verify and update any broken references, and ensure the project functions correctly in its new organization. This guide is not exhaustive; you might need additional steps based on your project setup.

| [Previous Pre-move and post-move guide](../../../../../harness-platform/new-experience/harness-platform-resources/organizations-and-projects/move-projects/pre-move-and-post-move-guide.md) | [Next Platform Access Control](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page provides step-by-step instructions to move a project from one organization to another within your Harness account. This process includes selecting the destination organization, confirming the move, and verifying the outcome.

Moving a project transfers a project and all its entities from one organization to another within your Harness account. The project retains its identifier, access control settings, and audit history. However, entities that reference organization-level resources \(such as connectors, secrets, or templates\) may break and require updates after the move.