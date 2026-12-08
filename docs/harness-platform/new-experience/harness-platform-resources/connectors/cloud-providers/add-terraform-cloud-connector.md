---
title: "add-terraform-cloud-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-terraform-cloud-connector.md
depth: 5
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which are available: Enterprise and Cloud.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Credentials**: A [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the Terraform API token.

## Add a Terraform Cloud connectorDirect link to heading(add-a-terraform-cloud-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Terraform Cloud**.

3

In **Choose your Edition**, select **Enterprise** or **Cloud**. Go to for the fields of each edition.

4

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

5

For **Enterprise**, in **Endpoint**, enter the URL of your Terraform Enterprise server, such as `https://terraform.company.com`.

6

In **Token**, click **Create or Select** to create a secret or select an existing one.

7

In **Connection**, **Delegate** is **Off** by default. Turn it on to route traffic through a Harness Delegate. When it is on, the **Delegate selector** is **Any Delegate** by default. Go to for the fields.

8

Optional: In **Metadata**, enter a **Description** and **Tags**.

9

Click **Create**. The connector appears in **Connectors**.

## EditionsDirect link to heading(editions)

Select **Enterprise** to connect to Terraform Enterprise.

Field

Description

**Endpoint**

The URL of your Terraform Enterprise server.

**Token**

A Harness secret that holds the API token.

Select **Cloud** to connect to Terraform.io.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add a Tanzu connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-tanzu-connector.md): Connect to Tanzu Application Service.

| [Previous Add a Tanzu connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-tanzu-connector.md) | [Next Artifact repositories](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Terraform Cloud connector lets Harness access Terraform Enterprise or Terraform Cloud \(Terraform.io\) with an API token.