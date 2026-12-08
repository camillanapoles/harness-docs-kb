---
title: "add-users"
path: /harness-ai/use-harness-platform/platform-access-control/add-users.md
depth: 3
in_degree: 11
out_degree: 11
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- Import users and groups from your Identity Provider \(IdP\) through .
- at the account, organization, or project scope.
- to grant permissions and access.
- Review and edit and assignments.
- from a Harness scope.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you manage users, ensure you have the following:
- **User management permissions**: A role, such as **Account Admin**, that has [permission](../../../harness-ai/use-harness-platform/platform-access-control/permissions-reference.md) to invite and manage users.
- **Target scope access**: Access to the where the user belongs, at the **Account**, **Organization**, or **Project** level.
- **Authentication method**: A configured [authentication method](../../../harness-platform/new-experience/harness-platform-resources/authentication/authentication-overview.md), which determines whether Harness sends invitation emails.

**RECOMMENDATION**

You can also create [service accounts](../../../harness-ai/use-harness-platform/platform-access-control/add-and-manage-service-account.md) in Harness for programmatic access instead of individual user accounts.
* * *

### Use automated provisioningDirect link to heading(use-automated-provisioning)

You can use automated provisioning to keep Harness users and groups in sync with your Identity Provider \(IdP\), including:
- [Okta SCIM](../../../harness-ai/use-harness-platform/platform-access-control/provision-users-with-okta-scim.md)
- [Microsoft Entra ID SCIM](../../../harness-ai/use-harness-platform/platform-access-control/provision-users-and-groups-using-azure-ad-scim.md)
- [OneLogin SCIM](../../../harness-ai/use-harness-platform/platform-access-control/provision-users-and-groups-with-one-login-scim.md)
- [Just-in-time provisioning](../../../harness-ai/use-harness-platform/platform-access-control/just-in-time-user-provisioning.md)

When you use automated provisioning, users and user groups are imported from your IdP, and then you to the imported users and groups in Harness. For imported users and groups, you manage group metadata, group membership, and user profiles in your IdP, and you manage their role and resource group assignments in Harness. You can also create users and user groups directly in Harness, but any users or groups imported from your IdP must be managed in your IdP.

For example, if you use Okta as your IdP, you create a user group in Okta and assign users to that group in Okta. When the user group is first imported into Harness, the group and the group members are not associated with any roles or resource groups. You must assign roles and resource groups to the user group in Harness. The group members then inherit permissions and access from the role and resource group that is assigned to the user group.
* * *

### Add users manuallyDirect link to heading(add-users-manually)

Add users manually when you do not use automated provisioning, or when you need to invite an individual outside your IdP sync.

You can add up to 50,000 users in paid plans. Free plans and Harness Community Edition accounts are limited to 1,500 users.

When a new user is added to a project, the user is automatically added to the `All Organization Users` user group of the parent organization. However, when a user is removed from a project, they are not removed from the `All Organization Users` user group of the parent organization.
1. In Harness, navigate to the where you want to add the user.
  - To add a user at the **Account** scope, select **Account Settings**, and then select **Access Control**.
  - To add a user at the **Organization** scope, navigate to **Account Settings**, select **Organizations**, select the relevant organization, and then select **Access Control**.
  - To add a user at the **Project** scope, navigate to **Projects**, select the relevant project, and then select **Access Control**.
2. Select **New User**.
3. In **Users**, enter the email address that the user will use to log in to Harness.
You can add multiple users at once by entering multiple email addresses.
4. In **User Group\(s\)**, assign the user to one or more [user groups](../../../harness-ai/use-harness-platform/platform-access-control/add-user-groups.md).
When assigned to a user group, the user inherits the assigned to that group.
You can also assign roles and resource groups directly to individual users.
Users are not required to belong to user groups. However, user groups make it easier to manage permissions and access. Instead of modifying each user individually, you can edit the permissions and access for the entire group at once.
5. In **Role**, assign roles and resource groups directly to the new user.
If you selected any **User Groups**, the role and resource group assignments inherited from those groups *are not* listed in **Role**.
If you did not select any user groups, you must select a role. Without a role, either direct or inherited from a user group, the user does not have any permissions or access in Harness.
6. Click **Apply**. Users receive a verification email at the addresses you entered. When the user logs in to Harness, the user creates a password, the email address is verified, and the user's name attribute is updated.

#### Set default landing URL for invited usersDirect link to heading(set-default-landing-url-for-invited-users)

Set a default landing URL to direct a new user to a specific page or dashboard when they first log in.

Currently, this feature is behind the feature flag `PL_PREFERENCE_LANDING_PAGE_URL`. Contact [Harness Support](mailto:support@harness.io) to enable it.
1. In the invitation form, enter the email addresses of the users you want to invite.
2. In the **Default Landing URL** field, specify the URL you want the invited user to be redirected to after they accept the invitation. For example, you set it to `https://app.harness.io/ng/account/<account-id>/module/ssca/projects` for the SCS homepage.
3. Send the invitation.

After the user accepts the invite and logs in, Harness redirects them to the specified URL.

#### Update user preferencesDirect link to heading(update-user-preferences)

Users update their own default landing URL from their profile settings, which overrides the URL set at invitation.
1. Sign in as the invited user.
2. Navigate to the user profile.
3. Select the **Preferences** tab.
4. Update the **Default Landing URL** to the desired page, such as `https://app.harness.io/ng/account/account/<account-id>/module/cf/home/projects` for the Feature Flags homepage.
5. Save the changes.

The next time the user logs in, Harness redirects them to the updated URL.

#### Invitation emailsDirect link to heading(invitation-emails)

Whether a new user receives an invitation email depends on your authentication configuration. When you add a user, Harness checks your [authentication method](../../../harness-platform/new-experience/harness-platform-resources/authentication/authentication-overview.md) and email invite preferences to determine if an email invitation should be sent:
- **Login via a Harness account or public OAuth providers**: The invited user gets an email invitation. The user is listed on **Pending Users** until the user accepts the invitation.
- **SAML, LDAP, or OAuth with**`PL_NO_EMAIL_FOR_SAML_ACCOUNT_INVITES`**enabled**: Harness adds the user directly to the **Active Users** list and does not send an email to the user.
- **SAML, LDAP, or OAuth with**`AUTO_ACCEPT_SAML_ACCOUNT_INVITES`**enabled**: Harness adds the user directly to the **Active Users** list and sends a notification email to the user.
- **SAML, LDAP, or OAuth with both feature flags enabled**: `PL_NO_EMAIL_FOR_SAML_ACCOUNT_INVITES` takes precedence over `AUTO_ACCEPT_SAML_ACCOUNT_INVITES`. Harness adds users directly to the **Active Users** list and does not send invitation emails.
* * *

### Assign roles and resource groupsDirect link to heading(assign-roles-and-resource-groups)

Assign roles and resource groups when a user needs permissions and access in Harness. Users inherit roles and resource groups from [group membership](../../../harness-ai/use-harness-platform/platform-access-control/add-user-groups.md), or you assign roles and resource groups directly to individual users. Go to for more information on assigning roles and resource groups.

To manage users in Harness, you need a role, such as **Account Admin**, that has [permission](../../../harness-ai/use-harness-platform/platform-access-control/permissions-reference.md) to manage users.

#### Follow the principle of least privilegeDirect link to heading(follow-the-principle-of-least-privilege)

Grant each user the minimum access and permissions necessary to complete their tasks, and nothing more. This is the principle of least privilege \(PoLP\).

RBAC is additive, so least privilege matters. The total expanse of a user or service account's permissions and access is the sum of all the roles and resource groups from all user groups they belong to, as well as any roles and resource groups assigned directly to them as an individual user or service account.

Harness includes some built-in roles and resource groups. To ensure the least privilege, consider:
- Being selective in the way you apply roles and resource groups.
- Creating your own roles and resource groups as needed for refined access control.

#### View role bindingsDirect link to heading(view-role-bindings)

Review role bindings to confirm which permissions a user holds and where each assignment originates.
1. In Harness, navigate to the where the user exists.
  - To edit a user at the **Account** scope, select **Account Settings**, and then select **Access Control**.
  - To edit a user at the **Organization** scope, navigate to **Account Settings**, select **Organizations**, select the relevant organization, and then select **Access Control**.
  - To edit a user at the **Project** scope, navigate to **Projects**, select the relevant project, and then select **Access Control**.
2. Select the user you want to view.
3. Switch to the **Role Bindings** tab.
4. Select a .
  - **All**: List role bindings across all scopes.
  - **Account only**: List role bindings only at the account scope.
  - **Organization only**: List role bindings in the scope of a specific organization, but not the projects under that organization.
  - **Organization and Projects**: List role bindings in the scope of a specific organization and all projects under that organization.
5. Review the role bindings.
The **Assigned Through** column indicates the source of the role binding. Assignments are either **Direct** or inherited from a user group. If inherited, the user group name is listed.
The **Assigned At** column indicates the scope at which the assignment was made. If assigned at an organization or project scope, the organization and project name are listed.

#### Edit direct assignmentsDirect link to heading(edit-direct-assignments)

Edit direct assignments to change permissions for a single user without affecting any group. Use these steps to manage directly assigned role bindings.
1. In Harness, navigate to the where the user exists.
  - To edit a user at the **Account** scope, select **Account Settings**, and then select **Access Control**.
  - To edit a user at the **Organization** scope, navigate to **Account Settings**, select **Organizations**, select the relevant organization, and then select **Access Control**.
  - To edit a user at the **Project** scope, navigate to **Projects**, select the relevant project, and then select **Access Control**.
2. Select the user you want to edit.
3. Switch to the **Role Bindings** tab.
4. Select **Manage Role Bindings**.
5. In **Role Bindings**, select **Add**, then select a [role](../../../harness-ai/use-harness-platform/platform-access-control/add-manage-roles.md) and a [resource group](../../../harness-ai/use-harness-platform/platform-access-control/manage-resource-groups.md). Repeat to add more role bindings.
6. To delete a role binding, select the **Delete** icon.
7. Click **Save**.

#### Edit inherited assignmentsDirect link to heading(edit-inherited-assignments)

Inherited assignments come from user groups, so you change them either through group membership or through the group's own role bindings. There are several ways to edit inherited role bindings:
- Edit group membership through an individual user's profile. This is best for changing group membership for a single user.
- , rather than editing each user individually. This is useful for adding and removing multiple users at once.
- . Do this to change inherited role bindings without changing group membership.
- Edit group membership in your IdP. If you , group membership is managed through your IdP.

To edit group membership through a user's profile:
1. In Harness, navigate to the where the user exists.
  - To edit a user at the **Account** scope, select **Account Settings**, and then select **Access Control**.
  - To edit a user at the **Organization** scope, navigate to **Account Settings**, select **Organizations**, select the relevant organization, and then select **Access Control**.
  - To edit a user at the **Project** scope, navigate to **Projects**, select the relevant project, and then select **Access Control**.
2. Select the user you want to edit.
3. In the **Group Memberships** tab select a .
  - **All**: List groups across all scopes.
  - **Account only**: List groups only at the account scope.
  - **Organization only**: List groups in the scope of a specific organization, but not the projects under that organization.
  - **Organization and Projects**: List groups in the scope of a specific organization and all projects under that organization.
4. Select **\+ Add to a new User Group**, and then modify the user's group membership by selecting or deselecting groups accordingly.
  - To add the user to a group, search for and select the relevant group.
  - To remove the user from a group, search for and deselect the relevant group.
5. Click **Apply Selected**.
* * *

### Delete usersDirect link to heading(delete-users)

Delete a user to revoke their permissions and access in a Harness scope. Use these steps to delete a user from Harness.

If you , user accounts are managed by your IdP. Delete or deactivate the user in your IdP to revoke their access to Harness.

When a user is deleted from an account and then added back, their permissions are not restored immediately. It takes 5 to 10 minutes for the user to inherit their previous permissions.
1. Make sure you have a role, such as **Account Admin**, that has [permission](../../../harness-ai/use-harness-platform/platform-access-control/permissions-reference.md) to manage users.
2. In Harness, navigate to the where the user exists.
  - To delete a user at the **Account** scope, select **Account Settings**, and then select **Access Control**.
  - To delete a user at the **Organization** scope, navigate to **Account Settings**, select **Organizations**, select the relevant organization, and then select **Access Control**.
  - To delete a user at the **Project** scope, navigate to **Projects**, select the relevant project, and then select **Access Control**.
3. Locate the user you want to delete.
4. Select **More options** \(⋮\), and then select **Delete**.
* * *

### Related articlesDirect link to heading(related-articles)
- [Manage user groups](../../../harness-ai/use-harness-platform/platform-access-control/add-user-groups.md): Group users and manage their permissions in bulk.
- [Manage roles](../../../harness-ai/use-harness-platform/platform-access-control/add-manage-roles.md): Define the permissions you assign to users.
- [Manage resource groups](../../../harness-ai/use-harness-platform/platform-access-control/manage-resource-groups.md): Control which resources a user can access.
- [Manage service accounts](../../../harness-ai/use-harness-platform/platform-access-control/add-and-manage-service-account.md): Set up programmatic access instead of individual user accounts.

| [Previous Manage user groups](../../../harness-ai/use-harness-platform/platform-access-control/add-user-groups.md) | [Next User impersonation](../../../harness-ai/use-harness-platform/platform-access-control/user-impersonation.md) |

Last updated 8 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Harness user is any individual registered with Harness with a unique email address. Users can be associated with multiple Harness accounts, and they can be in multiple user groups. You assign [roles](../../../harness-ai/use-harness-platform/platform-access-control/add-manage-roles.md) and [resource groups](../../../harness-ai/use-harness-platform/platform-access-control/manage-resource-groups.md) directly to users, or they inherit them from [user groups](../../../harness-ai/use-harness-platform/platform-access-control/add-user-groups.md).