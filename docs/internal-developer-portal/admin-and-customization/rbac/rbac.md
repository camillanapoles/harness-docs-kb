---
title: "rbac"
path: /internal-developer-portal/admin-and-customization/rbac/rbac.md
depth: 3
in_degree: 2
out_degree: 12
images_b64: 0
---
### RBAC in IDP 2.0Direct link to heading(rbac-in-idp-20)

**Harness IDP 2.0** introduces **granular RBAC** across various IDP resources such as Catalog and Workflows. This means you now have precise control over **who can view or edit** your IDP resources. RBAC enables administrators to define **what actions users can perform** on specific resources, with scope-aware permissions aligned with **Harness Projects, Organizations, and Accounts**.

Harness IDP leverages the **platform hierarchy** and applies the same access control model as **Platform RBAC**. Go to [RBAC in Harness](../../../harness-platform/use-harness-platform/platform-access-control.md) to review the platform access control model.

### Before you beginDirect link to heading(before-you-begin)

Before configuring RBAC in Harness IDP:
- You must be an **Admin** at the **Account**, **Organization**, or **Project** scope.
- For newly created accounts, contact **Harness Support** to provision the first admin.

If you are not an admin, you may still configure certain RBAC settings if you have the required granular permissions:

**Feature**

**Required Permissions**

Users

View, Manage, Invite

User Groups

View, Manage

Resource Groups

View, Create/Edit, Delete

Roles

Also, ensure you understand the following concepts:
- [Scopes, Roles & Permissions](../../../internal-developer-portal/admin-and-customization/rbac/scopes.md)
- [Key Concepts of Harness Platform Hierarchy](../../../harness-platform/use-harness-platform/platform-access-control.md)
- [Catalog RBAC](../../../internal-developer-portal/admin-and-customization/rbac/catalog-rbac.md) & [Workflow RBAC](../../../internal-developer-portal/admin-and-customization/rbac/workflow-rbac.md) Principles

### RBAC configuration workflowDirect link to heading(rbac-configuration-workflow)

To configure RBAC in Harness IDP, follow these steps:
1. Go to **Account**, **Organization**, or **Project Settings** where you want to apply RBAC.
2. [Create roles with desired permissions](../../../harness-platform/use-harness-platform/platform-access-control/add-manage-roles.md).
3. \(Optional\) [Create resource groups to control access over certain resources](../../../harness-platform/use-harness-platform/platform-access-control/manage-resource-groups.md) to control access over specific resources.
4. [Create user groups](../../../harness-platform/use-harness-platform/platform-access-control/add-user-groups.md) and [add users](../../../harness-platform/use-harness-platform/platform-access-control/add-users.md).
5. to users or user groups.
6. \(Optional\) [Configure authentication](../../../harness-platform/use-harness-platform/authentication.md), if not already done.
* * *

### Permissions & resource scopesDirect link to heading(permissions-and-resource-scopes)

IDP 2.0 resources can be created at any scope, **Account**, **Organization**, or **Project**, and access is determined by the RBAC permissions configured at each level. You can use **predefined roles** or create **custom roles**, and organize permissions using **resource groups**. These follow the same model as the broader Harness RBAC framework.

**Resource**

**Permissions**

**Account Scope**

**Org Scope**

**Project Scope**

**Notes**

**Catalog**

✅

✅

✅

Core entities like **Component**, **API**, **Resource** can be managed at all scopes.

**Workflows**

View, Create/Edit, Delete, Execute

✅

✅

✅

Workflows can be created and executed at all scopes.

**Scorecards**

✅

❌

❌

Currently supported only at Account scope. Also governs [Tier Groups](../../../internal-developer-portal/use-idp/scorecards/create-scorecards/tier-groups.md); there is no separate Tier Group resource.

**Layouts**

View, Create/Edit

✅

Partial

Workflow Groups are supported at the Project and Org scopes. Other Layout functions are currently only supported at the Account scope.

**Plugins**

View, Create/Edit, Toggle, Delete

✅

❌

❌

Only supported at the Account scope.

**Teams**

✅

✅

✅

A permission on a Team also applies to the catalog entities that Team owns.

### Configure RBAC for account-level catalog entity creationDirect link to heading(configure-rbac-for-account-level-catalog-entity-creation)

This example shows how to configure RBAC to allow full control over Catalog entity creation and modification at the **Account scope** \(including all child resources\).

In this example, we use:
- A custom role: **IDP Catalog Create**
- *\(Optional\)* A custom resource group: **All Catalog Create Resources**
- *\(Optional\)* A custom user group: **Catalog Create Users**

The **All Catalog Create Resources** group exists at the **Account scope** and provides **Create/Edit** access to all Catalog entities across the account, including all organizations and projects. The **IDP Catalog Create** role includes the **Create/Edit** permission for Catalog resources.

You can access **Administrative Settings** from your Harness UI directly using the sidenavbar.

Access Admin Settings
* * *

**Step 1: Create the IDP Catalog Create role**

Create the IDP Catalog Create Role
1. In Harness, go to **Account Settings** → **Roles** under the **Access Control** section.
2. Click **New Role** to create a new role.
3. Name the role **IDP Catalog Create**. \(Optional: Add a description and tags.\)
4. Click **Save**.
5. Under **Permissions → Developer Portal**, select:
  - **Catalog** → **Create/Edit**
6. Click **Apply Changes**.

> Go to [Manage roles](../../../harness-platform/use-harness-platform/platform-access-control/add-manage-roles.md) \| [Permissions reference](../../../harness-platform/use-harness-platform/platform-access-control/permissions-reference.md) to configure roles and permissions.
* * *

***\(Optional\)*****Step 2: Create a custom resource group**
1. In Harness, go to **Account Settings** → **Resource Groups** under **Access Control**.
2. Click **New Resource Group**.
3. Name the group **All Catalog Create Resources**. \(Optional: Select a color, description, and tags.\)
4. Click **Save**.
5. For **Resource Scope**, choose **All \(including all Organizations and Projects\)**. This grants access to the selected resources across the account, including all orgs and projects.
6. For **Resources**, select **Specified**, and then add **Catalog** from the table.
7. Click **Save**.

> Go to [Manage resource groups](../../../harness-platform/use-harness-platform/platform-access-control/manage-resource-groups.md) to create and edit resource groups.
* * *

***\(Optional\)*****Step 3: Create the "Catalog Create Users" user group**
1. In Harness, go to **Account Settings** → **User Groups** under **Access Control**.
2. Click **New User Group**.
3. Name the group **Catalog Create Users**. \(Optional: Add a description and tags.\)
4. Under **Add Users**, select the users to include in this group.
5. Click **Save**.

> Go to [Manage user groups](../../../harness-platform/use-harness-platform/platform-access-control/add-user-groups.md) \| [Manage users](../../../harness-platform/use-harness-platform/platform-access-control/add-users.md) to add users and user groups.
* * *

**Step 4: Assign the role and resource group to the user group**
1. In Harness, go to **Account Settings** → **User Groups**.
2. Find the **Catalog Create Users** group and click **Manage Roles**.
3. Under **Role Bindings**, click **Add**.
4. For **Role**, select **IDP Catalog Create**.
5. For **Resource Group**, select **All Catalog Create Resources**.
6. Click **Apply**.

> Go to to assign roles to users and user groups.

This setup configures RBAC so that users in the **Catalog Create Users** group have **Create/Edit** access to Catalog entities at the **Account scope**, as well as within all Organizations and Projects under the account.

| [Previous RBAC](../../../internal-developer-portal/admin-and-customization/rbac.md) | [Next Scopes, Roles & Permission](../../../internal-developer-portal/admin-and-customization/rbac/scopes.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.