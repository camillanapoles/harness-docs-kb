---
title: "propelo-and-harness"
path: /engineering-insights-classic/use-software-engineering-insights/get-started/propelo-and-harness.md
depth: 3
in_degree: 2
out_degree: 6
images_b64: 0
---
### Get started with HarnessDirect link to heading(get-started-with-harness)

If you are new to Harness, go to [Get started with Harness](../../../feature-flags-classic/new-to-feature-flags-classic/get-started.md).

### Authentication, access, and user managementDirect link to heading(authentication-access-and-user-management)

Authentication, access, and user management are part of the Harness Platform. Permissions granted to users and user groups depends on their associations with resources and resource groups, which are controlled at the account and project level in Harness. Go to the following pages for details on authentication, access, and user management:
- [Harness Platform authentication \(including 2FA and SSO\)](../../../harness-platform/use-harness-platform/authentication.md)
- [Harness RBAC overview](../../../harness-platform/use-harness-platform/platform-access-control.md)

#### User rolesDirect link to heading(user-roles)

Harness SEI has three built-in user roles:
- SEI Admin
- SEI Collection Admin
- SEI Viewer

These roles replace the user roles that existed in Propelo \(Admin, Org Manager/Admin, Auditor, Limited User, Restricted User, Assigned Issue User, and Public Dashboard User\). In the Harness Platform, use [Harness RBAC](../../../harness-platform/use-harness-platform/platform-access-control.md) for access control. For example, you can [add user groups](../../../harness-platform/use-harness-platform/platform-access-control/add-user-groups.md) or [add user roles](../../../harness-platform/use-harness-platform/platform-access-control/add-manage-roles.md) according to your custom access needs.

### TerminologyDirect link to heading(terminology)

Some Propelo terminology changed to align with the Harness Platform.

Propelo term

Harness term

Comments

Tenant

Account

Dashboards

Insights

Create new insights or manage existing insights under the specific collection category.

Workspaces

Projects

Each Harness project is a workspace. Harness organizations are umbrellas over projects. SEI cannot track an organization as a conglomerate of the projects within it.

Global Settings

Customize

Located under **SEI Settings** in the module navigation. Only includes the **Dashboard Color Scheme** setting.

Audit Logs

Activity Logs

Located under **SEI Settings** in the module navigation.

Org Units

Collections

View collections or create new ones. Manage and edit existing collections based on the associated RBAC role the user has.

Org Unit Categories

Collection categories

Create and manage collection categories.

Org Users

Contributors

This refers to user records that contribute to metrics and insights. This is not the same as .

Org Managers/Admins

Collection Admins

Collection Admins cam manage and view their own collection.

The following terms are the same:
- Ingestion Satellites
- Integrations
- Profiles
- Propels
- Tables
- Trellis Score

The following features are not supported in the SEI module of Harness:
- License Usage
- Delegates \(Alternative: Ingestion Satellites\)
- Connectors \(Alternative: Integrations\)

| [Previous SEI Onboarding guide](../../../engineering-insights-classic/use-software-engineering-insights/get-started/sei-onboarding-guide.md) | [Next Enable the module](../../../engineering-insights-classic/use-software-engineering-insights/get-started/enable-the-sei-module.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In January 2023, Harness acquired Propelo, now called Harness Software Engineering Insights \(SEI\). This page provides information for former Propelo customers who are now using Software Engineering Insights in the Harness Platform.

This documentation is written for the SEI module within the Harness Platform. If you are migrating from standalone SEI \(formerly Propelo\), use the [standalone SEI documentation](https://docs.propelo.ai/welcome-to-propelo/) until your migration is complete.

Go to the [Harness blog](https://www.harness.io/blog/harness-acquires-propelo) for details on the acquisition.