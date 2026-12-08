---
title: "add-tanzu-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-tanzu-connector.md
depth: 5
in_degree: 3
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- How to use an optional to authenticate.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Tanzu credentials**: The endpoint URL, username, and password for your TAS environment. Create a [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the password before you start.
- **Delegate**: A Harness Delegate that can reach your TAS environment, with the Cloud Foundry Command Line Interface \(cf CLI\) installed. Go to [Install a Kubernetes delegate](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-kubernetes-delegate.md) to install one.

## Add a Tanzu connectorDirect link to heading(add-a-tanzu-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Tanzu**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

In **Endpoint URL**, enter the URL of your TAS API endpoint. For example, `https://tanzu.company.com`.

5

In **Username**, enter the username as plain text, or select a secret.

6

In **Password**, click **Create or Select** to create a secret or select an existing one.

7

Optional: In **Refresh Token**, create or select a secret that holds the refresh token. Go to for details.

8

In **Connection**, turn on **Delegate** to route traffic through your Harness Delegate. Harness needs your delegate to connect to your TAS environment.

9

Optional: In **Metadata**, enter a **Description** and **Tags**. Separate tags with commas or press Enter. Use the format `key:value` for object entries.

10

Click **Create**. The connector appears in **Connectors**.

## Refresh tokenDirect link to heading(refresh-token)

The **Refresh Token** field is optional. Harness uses the refresh token to verify your Tanzu instance. You still provide a username and password, which Harness uses to obtain a new refresh token. Retrieve the refresh token from the `config.json` file that you receive when you authenticate with the Cloud Foundry Command Line Interface \(cf CLI\), and store it as a Harness secret.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.

| [Previous Add a Spot connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-spot-connector.md) | [Next Add a Terraform Cloud connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-terraform-cloud-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Tanzu connector lets Harness authenticate to your Tanzu Application Service \(TAS\) environment. Use it to deploy applications to a TAS space.