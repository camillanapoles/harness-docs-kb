---
title: "add-gcp-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-gcp-connector.md
depth: 5
in_degree: 12
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which are available: Credentials File, Inherit from delegate, and OIDC.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **GCP credentials**: A service account key file in JSON format stored as a [Harness file secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-file-secrets.md), a delegate that runs in GCP, or a workload identity pool for OIDC.
- **IAM roles**: The service account or delegate needs IAM roles for the GCP services that your pipelines use.

## Add a GCP connectorDirect link to heading(add-a-gcp-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **GCP**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

In **Authentication**, select an option. The default is **Credentials File**. Go to for the fields of each option.

5

In **Connection**, set how Harness reaches GCP. **Delegate** is **Off** by default. Turn it on to route traffic through a Harness Delegate. **Secure Tunnel** is **Disabled** by default. Go to for the fields.

6

Optional: In **Metadata**, enter a **Description** and **Tags**.

7

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

Harness uses a service account key file.

Field

Description

**Credentials File**

A Harness file secret that holds the service account key in JSON format. Click **Create or Select** to reference the secret.

Harness uses the credentials of a Harness Delegate that runs in GCP, such as a delegate in Google Kubernetes Engine \(GKE\) with workload identity. No key is stored in Harness. Turn on **Delegate** in **Connection**, and make sure the delegate has the IAM roles that your pipelines need.

Harness uses workload identity federation, so no key is stored in Harness.

**Workload Pool ID**

The name of the workload identity pool, not the full resource path.

**Provider ID**

The name of the identity provider in the pool, not the full resource path.

**Project Number**

The numeric GCP project number, not the project ID.

**Service Account Email**

The email of the service account that Harness impersonates.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add a Kubernetes cluster connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-kubernetes-cluster-connector.md): Connect to a GKE cluster as a Kubernetes cluster.

| [Previous Add a Microsoft Azure connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-microsoft-azure-connector.md) | [Next Add a Kubernetes cluster connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-kubernetes-cluster-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A GCP connector lets Harness authenticate to your Google Cloud Platform account. Use it to pull artifacts from Google Artifact Registry or Google Cloud Storage, and to deploy to GCP services.