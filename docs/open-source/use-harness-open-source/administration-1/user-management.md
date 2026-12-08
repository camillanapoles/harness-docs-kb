---
title: "user-management"
path: /open-source/use-harness-open-source/administration-1/user-management.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
## AdministratorsDirect link to heading(administrators)

Administrators have full access to all users, projects and repositories in a Harness Open Source instance.

By default, the first user to login to a Harness Open Source instance will be configured as an administrator.

This behavior can be overridden by .

## UsersDirect link to heading(users)

Users can create their own projects and access existing projects where they are a [member](../../../open-source/use-harness-open-source/administration-1/project-management.md).

By default, anyone who can access the Harness Open Source instance can create a user account.

This behavior can be overridden by .

## Add a new userDirect link to heading(add-a-new-user)
1. Select **User Management** from the menu on the left, then select **New User**
2. Add the required details and select **Create User**
3. Harness Open Source will automatically generate a random password, share this password with the user

## Set admin accessDirect link to heading(set-admin-access)
1. Open the **User Management** view from the menu on the left, then locate the user in the list
2. From the [vertical ellipsis](https://en.wikipedia.org/wiki/Ellipsis) menu on the right, select **Set as admin**, then select **Confirm**

## Remove admin accessDirect link to heading(remove-admin-access)
1. Open the **User Management** view from the menu on the left, then locate the user in the list
2. From the [vertical ellipsis](https://en.wikipedia.org/wiki/Ellipsis) menu on the right, select **Remove admin**, then select **Confirm**

## Reset a user's passwordDirect link to heading(reset-a-users-password)
1. Open the **User Management** view from the menu on the left, then locate the user in the list
2. From the [vertical ellipsis](https://en.wikipedia.org/wiki/Ellipsis) menu on the right, select **Reset password**, then select **Confirm**
3. Harness Open Source will generate a new random password, share this password with the user

## User account settingsDirect link to heading(user-account-settings)

Users can manage their Harness Open Source profile by selecting their username from the menu on the left.

Users can also reset their password from this view.

## Generate user tokenDirect link to heading(generate-user-token)

Users can interact with the Harness Open Source API via authentication tokens.
1. Select your username from the menu on the left
2. Select **New token** and give the token a name
3. Choose a number of days the token will be valid from the **Expiration** menu, then select **Generate token**

Tokens carry many privileges; treat your user tokens as passwords and store them securely.

| [Previous Administration](../../../open-source/use-harness-open-source/administration-1.md) | [Next Project Management](../../../open-source/use-harness-open-source/administration-1/project-management.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Users can interact with the Harness Open Source [API](../../../open-source/use-harness-open-source/administration-1/overview.md) via authentication tokens.

A user is either an administrator, or a regular user. User management is only accessible to administrators.