---
title: "add-gitlab-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-gitlab-connector.md
depth: 5
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which are available: OAuth, Personal Token, and Password.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Credentials**: A [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the personal access token or password.
- **GitLab permissions**: The credentials need the same permissions that a user needs to perform the same actions, such as read and clone access to the repositories.

## Add a GitLab connectorDirect link to heading(add-a-gitlab-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **GitLab**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

Select the card for your GitLab deployment:
- **Cloud**: Connect to GitLab Cloud.
- **Self-Hosted**: Connect to GitLab Self-Hosted. In **Endpoint**, enter only the base URL, such as `https://gitlab.company.com`.

5

In **Authentication**, select an option. Go to for the fields of each option.

6

In **Cloning**, set the **Connection Type**. The default is **HTTP**. For **SSH**, click **Create or Select** in **SSH Key** to reference a Harness SSH credential secret. The key must be in PEM format, and the SSH credential **Username** must be `git`.

7

In **Resources**, enter the **Organization** and **Repository** to limit what the connector can access, and then enter a **Test Repository** that Harness uses to test the connection.

8

In **Connection**, set how Harness reaches GitLab. **Delegate** is **Off** by default. Turn it on to route traffic through a Harness Delegate. **Secure Tunnel** is **Disabled** by default. To use this connector with Harness Cloud build infrastructure, leave **Delegate** set to **Off**. Go to for the fields.

9

Optional: Enable **Token \(API Access\)** to use the connector for Git operations through the GitLab APIs, such as webhook triggers and Git status updates.

10

Optional: In **Metadata**, enter a **Description** and **Tags**.

11

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

Click **Connect** to open a new browser tab and authorize access to your GitLab account.

Harness authenticates with a personal access token.

Field

Description

**Username**

Enter `git`. Do not enter any other value.

**Personal Token**

A Harness secret that holds the personal access token. The token needs the `api`, `read_repository`, and `write_repository` scopes.

Harness authenticates with a username and password. This option does not work for GitLab accounts with two-factor authentication. Use **Personal Token** or **OAuth** instead.

**Password**

A Harness secret that holds the GitLab account password.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add a Bitbucket connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-bitbucket-connector.md): Connect to Bitbucket.

| [Previous Add a GitHub connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-github-connector.md) | [Next Add a Bitbucket connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-bitbucket-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A GitLab connector lets Harness access your GitLab repositories. Use it to pull code and other files, such as Helm charts, Kubernetes manifests, and Terraform scripts.