---
title: "add-git-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-git-connector.md
depth: 5
in_degree: 14
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which are available: Password and Key.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Credentials**: A [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the password or personal access token. For SSH, an [SSH credential secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-ssh-secrets.md).
- **Git provider permissions**: The credentials need the same permissions that a user needs to perform the same actions, such as read and clone access to the repositories.

## Add a Git connectorDirect link to heading(add-a-git-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Git**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

Select the authentication card: **Password** or **Key**. Go to for the fields of each option.

5

In **Endpoint**, enter only the base Git URL, such as `https://github.com`. Use **Resources** to specify the organization and repository.

6

In **Resources**, enter the **Organization** and **Repository**, and then enter a **Test Repository** that Harness uses to test the connection.

7

In **Connection**, set how Harness reaches the Git provider. **Delegate** is **Off** by default. Turn it on to route traffic through a Harness Delegate. To use this connector with Harness Cloud build infrastructure, leave **Delegate** set to **Off**. Go to for the fields.

8

Optional: In **Metadata**, enter a **Description** and **Tags**.

9

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

Harness authenticates with a username and password or personal access token.

Field

Description

**Username**

The Git account username. Enter it as **Plain Text**, or select the dropdown to reference a Harness secret.

**Password**

A Harness secret that holds the password or personal access token.

Harness authenticates with an SSH key. By default, Harness clones with tokens. The SSH key overrides this so that Harness clones with `git+ssh`.

**SSH Key**

A Harness SSH credential secret. The SSH credential **Username** must be `git`, and the key must be in PEM format.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add a GitHub connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-github-connector.md): Connect to GitHub.

| [Previous Code repositories](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories.md) | [Next Add a GitHub connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-github-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Git connector lets Harness access any Git provider over HTTP or SSH. Use it when Harness does not have a dedicated connector for your Git provider.