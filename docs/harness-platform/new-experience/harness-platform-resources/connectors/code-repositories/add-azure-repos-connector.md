---
title: "add-azure-repos-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-azure-repos-connector.md
depth: 5
in_degree: 4
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which Azure Repos uses: Personal Token.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Azure Repos**: An Azure DevOps project with at least one repository.
- **Credentials**: An [Azure Repos personal access token](https://learn.microsoft.com/en-us/azure/devops/organizations/accounts/use-personal-access-tokens-to-authenticate) stored as a [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md).

To connect to Azure services such as Azure Container Registry, go to [Add a Microsoft Azure connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-microsoft-azure-connector.md).

## Add an Azure Repos connectorDirect link to heading(add-an-azure-repos-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Azure Repos**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

Select the card for your Azure Repos deployment:
- **Cloud**: Connect to Azure Repos Cloud.
- **Enterprise**: Connect to Azure Repos Enterprise. In **Endpoint**, enter only the base URL, such as `https://azurerepos.company.com`.

5

In **Authentication**, enter the **Username** and **Personal Token**. Go to for the fields.

6

Click **More options** to show the remaining settings.

7

In **Cloning**, set the **Connection Type**. The default is **HTTP**.

8

In **Resources**, enter the **Organization** and **Repository** to limit what the connector can access, and then enter a **Test Repository** that Harness uses to test the connection.

9

In **Connection**, set how Harness reaches Azure Repos. **Delegate** is **Off** by default. Turn it on to route traffic through a Harness Delegate. **Secure Tunnel** is **Disabled** by default. To use this connector with Harness Cloud build infrastructure, leave **Delegate** set to **Off**. Go to for the fields.

10

Optional: In **Token \(API Access\)**, select a token secret. API access is required for Git event triggers, webhooks, and build and pull request status updates.

11

Optional: In **Metadata**, enter a **Description** and **Tags**.

12

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

Harness authenticates with an Azure Repos personal access token.

Field

Description

**Username**

Your Azure DevOps username.

**Personal Token**

A Harness secret that holds the personal access token.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add a Git connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-git-connector.md): Connect to any Git provider.

| [Previous Add a Bitbucket connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-bitbucket-connector.md) | [Next Ticketing systems](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

An Azure Repos connector lets Harness access Azure Repos projects and individual repositories. Use it to pull code and other files, such as Helm charts, Kubernetes manifests, and Terraform scripts.