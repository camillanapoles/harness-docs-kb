---
title: "organizations-and-projects"
path: /harness-ai/use-harness-platform/organizations-and-projects.md
depth: 2
in_degree: 10
out_degree: 6
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this section, you will be able to:
- Understand the and how it organizes work in Harness.
- to group related projects and teams.
- where your teams perform their daily work.
* * *

### Before you beginDirect link to heading(before-you-begin)
- **Harness account basics**: Understand what a is and how it serves as the top-level container.
- **RBAC fundamentals**: Familiarity with [role-based access control](../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md) helps you understand permission boundaries at each level.
- **Admin permissions**: Creating organizations requires account-level permissions. Creating projects requires organization-level permissions. To check your permissions, go to [Manage roles](../../harness-ai/use-harness-platform/platform-access-control/add-manage-roles.md).
* * *

### Hierarchy overviewDirect link to heading(hierarchy-overview)

Harness uses a three-tier hierarchy to organize your work:

```
Account
 └── Organization
   └── Project
```
**Account** is the highest level for all operations you perform in Harness. It is where you define your organizational structure, manage global settings, and control access across all users and projects.

**Organization** groups projects that share a common purpose or business goal, such as business units, product lines, or departments.

**Project** is where your teams do their day-to-day work, containing pipelines, services, environments, and module-specific resources.

#### Resource inheritanceDirect link to heading(resource-inheritance)

You can create resources such as [connectors](../../harness-ai/use-harness-platform/connectors.md) at different levels: **account**, **organization**, or **project**. Resources you define at a higher level are automatically available at lower levels, which reduces duplication and keeps configuration consistent.
- **Account-level resources** are available to all organizations and projects.
- **Organization-level resources** are available only to that organization and its projects.
- **Project-level resources** are only available within that specific project.
* * *

### OrganizationsDirect link to heading(organizations)

A Harness organization \(or *org*\) groups together projects that share a common purpose or business goal. Each organization can contain multiple projects and provides a natural boundary for managing your teams, access, and shared resources.

Organizations represent higher-level groupings, such as:
- **Business units:** Sales Engineering, Customer Success, Product Development
- **Product lines:** Payment Platform, Identity Services, Analytics
- **Departments:** Engineering, Operations, Security
- **Geography:** APAC Operations, EMEA Services, Americas

Go to to set one up, and go to to add members.
* * *

### ProjectsDirect link to heading(projects)

A Harness project is where your teams do their day-to-day work. Projects contain the users, pipelines, and the resources needed to build, deploy, test, and operate applications.

For example, a project might have a Harness CI pipeline to build code and push an image to a repo and a Harness CD pipeline to pull and deploy that image to a cloud platform.

Common project patterns typically represent:
- **Application or service teams:** Payment API, User Service, Analytics Dashboard
- **Platform or infrastructure teams:** Platform Team, Mobile Team, Data Engineering
- **Individual workloads within an organization:** Microservices Backend, Frontend Web App, Batch Processing

Projects give your teams a shared workspace while allowing them to operate independently. You can add an unlimited number of Harness projects to an organization. All projects in the organization can use the organization's resources.

Much like account-level roles, project members can be assigned Project Admin, Member, and Viewer roles.

The ability to create organizations and projects varies based on your account type. With a free account:
- A default organization and project are already created for you.
- You **cannot** create another new organization. However, you can create multiple projects within the default organization, and invite collaborators into the default organization.

Harness recommends creating a sample project with a few pilot users to get familiar with the Platform.

Go to to set one up.
* * *

### Related articlesDirect link to heading(related-articles)
- - High-level explanation of the hierarchy.
- [Platform Onboarding Guide](../../harness-ai/new-to-harness-platform/get-started.md) - Step-by-step setup including organizations and project creation.
- [RBAC in Harness](../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md) - Understand permissions at account, org, and project scopes.
- [Move Projects Between Organizations](../../harness-ai/use-harness-platform/organizations-and-projects/move-projects/move-projects-across-organization.md) - Transfer projects when ownership changes.

| [Previous Manage public keys](../../harness-ai/use-harness-platform/authentication/manage-public-keys.md) | [Next Overview](../../harness-ai/use-harness-platform/organizations-and-projects/move-projects.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Within a Harness account, you organize your work using organizations and projects. This structure helps your teams collaborate effectively while keeping ownership, access, and configuration clearly defined.