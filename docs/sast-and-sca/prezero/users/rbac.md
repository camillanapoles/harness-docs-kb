---
title: "rbac"
path: /sast-and-sca/prezero/users/rbac.md
depth: 3
in_degree: 6
out_degree: 2
images_b64: 3
---
## Roles-based access control \(RBAC\)Direct link to heading(roles-based-access-control-rbac)

**Roles-based access control \(RBAC\)** is the practice of assigning permissions to users based on their role within an organization. Because RBAC eliminates the need to set permissions individually, you get a more straightforward access management approach that's less error-prone.

## RBAC in Qwiet AI by HarnessDirect link to heading(rbac-in-qwiet-ai-by-harness)

There are several concepts you should be familiar with when working with the Qwiet AI by Harness role-based access control \(RBAC\) feature:
- A **team** is a group of users and applications \(e.g., Team A consists of Alice, Bob, and Charlie and App1, App2, and App3\).
- All users must have a role in your organization
- A user can belong to one or more teams. If a user belongs to more than one team, they must be assigned a role in the context of each team to which they belong. The roles do not have to be the same \(e.g., Alice is an admin for Team A, whereas she is a member in Team B\).
- Roles that you assign to users are additive; this means that the user can do everything their organization role permits and their team roles permit.
- Organization roles allow users to perform actions on an organizational level \(e.g., log in to the organization and read basic information about the organization\). However, this does not grant access to apps by default; the user must be assigned to one or more teams to see apps.

## RolesDirect link to heading(roles)

There are **organization roles** and **team roles** available.

### Organization rolesDirect link to heading(organization-roles)

**Role**

**Description**

Super Admin

Permitted all actions except deleting the organization and deleting/demoting other super admins. Can add applications.

Power User

Permitted all app-related actions \(including adding and deleting apps\). Can add apps.

Member

Permitted all finding-related actions. Cannot destroy data \(e.g., delete apps\) and is limited to updating findings metadata.

Guest

Can view findings-related information.

Team Defined

Can log into the organization, but cannot access any data unless added to a team.

Collaborator

**Deprecated.** Orgs created after the release of RBAC will not be shown this option. Can perform any non-destructive action.

### Team rolesDirect link to heading(team-roles)

Team Admin

Permitted all app-related actions \(including deleting apps\) for their team. Can add apps to their teams and move apps from one team to another, as long as they are a team admin for both teams.

Team Manager

Permitted all app-related actions \(except deleting apps\) for their team. Can add apps to their teams and move apps from one team to another, as long as they are a team manager for both teams.

Team Member

Can perform findings-related actions, but cannot destroy data \(e.g., delete apps\). Can update findings metadata.

Team Developer

Same as **Team Member**. Can also submit applications for analysis.

Team Guest

Can view findings-related data.

## Sample usageDirect link to heading(sample-usage)

The following examples will show how organization roles and team roles work and how the permissions granted to a user are additive.

### Example 1Direct link to heading(example-1)

Alice is assigned to the ExampleCo org as **team defined** in this example. In this case, she can log into Qwiet, but she will not be able to see any applications, findings, and so on.

![][img-1]

RBAC Example 1

### Example 2Direct link to heading(example-2)

Alice is assigned to the ExampleCo org as a **member** in this example. She can see all applications, including findings data, but she can only modify the findings metadata.

![][img-2]

RBAC Example 2

### Example 3Direct link to heading(example-3)

In this example, Alice is granted a **team defined** role, granting her permission to log in to the organization. She is also a member of **Team A**, allowing her access to Apps A and B.

![][img-3]

RBAC Example 3

## Custom RolesDirect link to heading(custom-roles)

Custom Roles gives administrators the flexibility to create their own roles with specific sets of permissions. This allows organizations to grant users the exact level of access they need to perform their duties, whether at the **organization** or **team** level. Organizations can have a maximum of 10 custom roles.

### Creating a Custom RoleDirect link to heading(creating-a-custom-role)

To create a new custom role, follow these steps:
1. Navigate to [Manage Roles](https://app.shiftleft.io/organization/roles) in **Organization Settings**.
2. Click on the **\+ Create Role** button.
3. Select the **Resource Type**:
  - **Organization**: These roles grant permissions across the entire organization.
  - **Team**: These roles grant permissions only within a team's context.
4. Provide a **Role Name** and a **Role Description**:
  - **Role Name**: Give your role a clear and descriptive name, such as "Security Auditor" or "Developer".
  - **Role Description**: Briefly explain the purpose of the role to help others understand its intended use.
5. Assign Scopes:
  - **Scopes** are individual permissions that you can assign to the role. Select the scopes that correspond to the actions you want users with this role to be able to perform. For a detailed list of available scopes, see the "Available Scopes" section below.
6. Save the Role: Once you're satisfied with your configuration, click **Create Role** to create the new custom role.

### Available ScopesDirect link to heading(available-scopes)

Here is a list of all the scopes you can use to build your custom roles. They are grouped by their general function to help you find what you need.

#### Application ManagementDirect link to heading(application-management)
- `app_group:delete`: Allows deleting application groups.
- `app_group:update`: Allows updating application groups.
- `apps:list`: Allows listing applications.
- `project:archive`: Allows archiving a project.
- `project:create`: Allows creating a new project.
- `project:delete`: Allows deleting a project.
- `project:read`: Allows viewing project details.
- `project:update`: Allows updating project settings.

#### Authentication & AccessDirect link to heading(authentication--access)
- `auth_provider:*`: Grants full access to authentication providers.
- `kontra:login`: Allows to log in to Kontra.
- `kontra:read`: Allows reading Kontra-related data.
- `saml_config:create`: Allows creating SAML configurations.
- `saml_config:delete`: Allows deleting SAML configurations.
- `saml_config:list`: Allows listing SAML configurations.
- `saml_config:update`: Allows updating SAML configurations.

#### AutoFixDirect link to heading(autofix)
- `autofix:read`: Allows reading AutoFix suggestions.
- `autofix:request`: Allows requesting an AutoFix suggestion.
- `autofix_pat:read`: Allows to read Personal Access Tokens used to create AutoFix Pull Requests.
- `autofix_pat:write`: Allows to manage Personal Access Tokens used to create AutoFix Pull Requests.

#### Findings & VulnerabilitiesDirect link to heading(findings--vulnerabilities)
- `finding_assign:update`: Allows assigning a finding to a user.
- `finding_comment:create`: Allows adding comments to findings.
- `finding_comment:list`: Allows listing comments on findings.
- `finding_comment:read`: Allows reading comments on findings.
- `finding_fixed:update`: Allows marking a finding as fixed.
- `finding_ignore:update`: Allows ignoring a finding.
- `finding_status:update`: Allows updating the status of a finding.
- `findings:create`: Allows creating new findings.
- `findings:list`: Allows listing all findings.
- `findings:read`: Allows viewing the details of a finding.
- `findings:update`: Allows updating findings.
- `sca:read`: Allows reading Software Composition Analysis \(SCA\) data.
- `vuln_assign:write`: Allows assigning vulnerabilities.
- `vuln_status:write`: Allows updating the status of vulnerabilities.
- `vulns:read`: Allows reading vulnerability data.

#### IntegrationsDirect link to heading(integrations)
- `azureboard_association:read`: Grants access to read Azure Boards project associations for applications.
- `azureboard_association:write`: Allows creating or modifying Azure Boards project associations for applications.
- `azureboard_auth:write`: Permits configuring Azure Boards authentication for the organization.
- `azureboard_workitem:read`: Grants access to read Azure Boards work items linked to findings or projects.
- `azureboard_workitem:write`: Allows creating or updating Azure Boards work items from findings or projects.
- `github:install`: Allows installing the GitHub integration.
- `github_fork_demo:create`: Allows creating a demo by forking on GitHub.
- `github_repos:list`: Allows listing connected GitHub repositories.
- `github_user_repo:create`: Allows creating a repository for a user on GitHub.
- `jira_app:write`: Allows writing to the Jira application.
- `jira_association:create`: Allows creating associations with Jira.
- `jira_association:read`: Allows reading associations with Jira.
- `jira_issue:read`: Allows reading Jira issues.
- `jira_issue:write`: Allows writing to Jira issues.
- `scim:create`: Allows creating SCIM resources.
- `scim:delete`: Allows deleting SCIM resources.
- `scim:read`: Allows reading SCIM resources.
- `scim:update`: Allows updating SCIM resources.
- `slack:update`: Allows updating Slack integration settings.

#### Organization & Team ManagementDirect link to heading(organization--team-management)
- `org:update`: Allows updating organization settings.
- `org_audit_trail:read`: Allows reading the organization's audit trail.
- `org_configuration:read`: Allows reading the organization's configuration.
- `org_configuration:write`: Allows writing to the organization's configuration.
- `org_invitations:create`: Allows creating new user invitations.
- `org_invitations:delete`: Allows deleting pending user invitations.
- `org_invitations:list`: Allows listing user invitations.
- `org_user:delete`: Allows deleting a user from the organization.
- `org_user:list`: Allows listing all users in the organization.
- `org_user:update`: Allows updating a user's details.
- `roles:create`: Allows creating new roles.
- `roles:delete`: Allows deleting existing roles.
- `roles:list`: Allows listing all roles.
- `roles:update`: Allows updating existing roles.
- `scopes:list`: Allows listing all available scopes.
- `team_apps:update`: Allows updating the applications associated with a team.
- `team_memberships:update`: Allows updating team memberships.
- `teams:create`: Allows creating new teams.
- `teams:delete`: Allows deleting teams.
- `teams:list`: Allows listing all teams.
- `teams:read`: Allows viewing team details.
- `teams:update`: Allows updating team settings.

#### Scans & AnalysisDirect link to heading(scans--analysis)
- `check_analysis_configuration:list`: Allows listing check-analysis configurations.
- `check_analysis_configuration:read`: Allows reading check-analysis configurations.
- `check_analysis_configuration:write`: Allows creating or changing check-analysis configurations.
- `cold_start_subscription:read`: Allows reading cold start subscription details.
- `cold_start_subscription:update`: Allows updating cold start subscriptions.
- `org_inspect_configuration:create`: Allows creating inspect configurations for the organization.
- `org_inspect_configuration:validate`: Allows validating inspect configurations.
- `org_runs:create`: Allows initiating new runs for the organization.
- `org_runs:read`: Allows reading the results of organization runs.
- `pipelinestatus:read`: Allows reading the status of the pipeline.
- `scan_status:update`: Allows updating the status of a scan.
- `scans:create`: Allows initiating new scans.
- `scans:read`: Allows reading scan results.
- `uploads:write`: Allows uploading results and other artifacts.

#### System & GeneralDirect link to heading(system--general)
- `blocked_seats:list`: Allows listing blocked seats.
- `blocked_seats:update`: Allows updating blocked seats.
- `log:write`: Allows writing to logs.
- `metrics:write`: Allows writing metrics.
- `org_alert_notification:read`: Allows reading organization alert notifications.
- `org_alert_notification:update`: Allows updating organization alert notifications.
- `org_backup:read`: Grants access to view organization backups and retrieve backup download links.
- `org_metrics:read`: Allows reading organization metrics.
- `org_user_notification:create`: Allows creating user notifications.
- `org_user_notification:delete`: Allows deleting user notifications.
- `org_user_notification:read`: Allows reading user notifications.
- `org_user_notification:update`: Allows updating user notifications.
- `policies:customer`: Relates to customer-specific policies.
- `reports:read`: Allows reading reports.
- `seats:claim`: Allows claiming a seat.
- `seats:delete`: Allows deleting a seat.
- `seats:list`: Allows listing all seats.
- `seats:write`: Allows writing to seat data.
- `subscriptions_trial:update`: Allows updating trial subscriptions.
- `tokens:create`: Allows creating integration tokens.
- `tokens:delete`: Allows deleting integration tokens.
- `tokens:list`: Allows listing integration tokens.
- `versions:read`: Allows reading version information.
- `webhook:read`: Allows to read the webhook configuration and events
- `webhook:write`: Allows to manage the webhook configuration

| [Previous Users](../../../sast-and-sca/prezero/users.md) | [Next User permissions](../../../sast-and-sca/prezero/users/permissions.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Qwiet dashboard allows you to collaborate with others regarding any security vulnerabilities identified. You can view vulnerabilities on a per-application basis, assign findings for review/follow-up, communicate with one another regarding specific vulnerabilities, and more.

Depending on their assigned roles, users can view different data and perform various actions in Qwiet.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
[img-2]: data:image/png;base64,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
[img-3]: data:image/png;base64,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
