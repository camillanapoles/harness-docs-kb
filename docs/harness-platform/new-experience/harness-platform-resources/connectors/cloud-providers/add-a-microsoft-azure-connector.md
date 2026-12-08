---
title: "add-a-microsoft-azure-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-microsoft-azure-connector.md
depth: 5
in_degree: 9
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which are available: Credentials, Inherit, and OIDC.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Azure access**: An App Registration or a managed identity with a role on the subscription or resource group that Harness operates on.
- **Delegate**: A Harness Delegate. Harness requires a delegate for every authentication option. For **Inherit**, the delegate must run in your Azure subscription or AKS cluster.

## Add an Azure connectorDirect link to heading(add-an-azure-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Azure**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

In **Authentication mechanism**, select **Credentials**, **Inherit**, or **OIDC**. Go to for the fields of each option.

5

In **Environment**, select **Azure Global** or **US Government**. Then enter the fields of the authentication option.

6

In **Connection**, **Delegate** is **On**. Click **Select a Delegate** in **Delegate selector** to choose the delegate. Go to for the fields.

7

Optional: In **Metadata**, enter a **Description** and **Tags**.

8

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

Harness authenticates with an Azure App Registration.

Field

Description

**Application ID**

The Application \(client\) ID of the App Registration.

**Tenant ID**

The Directory \(tenant\) ID of your Microsoft Entra ID.

**Authentication**

Select **Secret** or **Certificate**.

**Secret**

Appears when **Authentication** is **Secret**. Click **Create or Select** to reference a Harness secret.

**Certificate**

Appears when **Authentication** is **Certificate**. Click **Create or Select** to reference a Harness secret. Harness supports PEM certificate files only.

Harness inherits the credentials of the delegate that runs in your Azure subscription or AKS cluster.

Select **System Assigned Managed Identity** or **User Assigned Managed Identity**.

**Client Id**

For **User Assigned Managed Identity** only. The client ID of the managed identity.

Harness issues short-lived tokens that Azure validates through workload identity federation. No secret is stored in Harness.

The Application \(client\) ID of the App Registration or managed identity with the federated credential.

**Audience**

Optional. The audience of the token.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add a Docker connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md): Connect to a Docker registry.

| [Previous Add an AWS connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-aws-connector.md) | [Next Add a Google Cloud Platform \(GCP\) connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-gcp-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

An Azure connector lets Harness authenticate to your Azure subscription. Use it to pull images from Azure Container Registry \(ACR\), deploy to Azure Kubernetes Service \(AKS\) and Azure Web Apps, and provision infrastructure.

To connect to Azure Repos, go to [Add an Azure Repos connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-azure-repos-connector.md).