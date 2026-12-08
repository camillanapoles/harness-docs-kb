---
title: "add-bitbucket-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-bitbucket-connector.md
depth: 5
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which are available for Bitbucket Cloud and Bitbucket Data Center.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Credentials**: A [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the token. Use an account-level or workspace-level token. Repository-level tokens are not supported.
- **Bitbucket permissions**: The credentials need the same permissions that a user needs to perform the same actions, such as read and clone access to the repositories.

## Add a Bitbucket connectorDirect link to heading(add-a-bitbucket-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Bitbucket**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

Select the card for your Bitbucket deployment:
- **Cloud**: Connect to Bitbucket Cloud.
- **Self-Hosted**: Connect to Bitbucket Data Center. In **Endpoint**, enter only the base URL, such as `https://bitbucket.company.com`.

5

In **Authentication**, enter the **Username** and **Password**. Go to for the values that each deployment supports.

6

In **Cloning**, set the **Connection Type**. The default is **HTTP**. For SSH, the key must be in PEM format, and the SSH credential **Username** must be `git`.

7

In **Resources**, enter the **Organization** and **Repository** to limit what the connector can access, and then enter a **Test Repository** that Harness uses to test the connection.

8

In **Connection**, set how Harness reaches Bitbucket. **Delegate** is **Off** by default. Turn it on to route traffic through a Harness Delegate. **Secure Tunnel** is **Disabled** by default. To use this connector with Harness Cloud build infrastructure, leave **Delegate** set to **Off**. Go to for the fields.

9

Optional: In **API Access**, select **Access Token** or **Username & Token**. API access is required for Git-based triggers, webhooks, and Git status updates.

10

Optional: In **Metadata**, enter a **Description** and **Tags**.

11

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

Enter your Bitbucket username as **Plain Text** in **Username**, and reference a Harness secret in **Password** that holds one of the following.

Credential

Description

**API token**

Recommended. Use it with your Bitbucket username.

**Access token**

Use it with the username `x-bitbucket-api-token-auth`.

**App password**

Deprecated. App passwords stop working after June 9, 2026. Migrate to API tokens.

Enter your Bitbucket username as **Plain Text** in **Username**, and reference a Harness secret in **Password** that holds an HTTP access token. API tokens and app passwords are not supported on Bitbucket Data Center.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add an Azure Repos connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-azure-repos-connector.md): Connect to Azure Repos.

| [Previous Add a GitLab connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-gitlab-connector.md) | [Next Add an Azure Repos connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-azure-repos-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Bitbucket connector lets Harness access your Bitbucket repositories. Harness supports Bitbucket Cloud and Bitbucket Data Center.