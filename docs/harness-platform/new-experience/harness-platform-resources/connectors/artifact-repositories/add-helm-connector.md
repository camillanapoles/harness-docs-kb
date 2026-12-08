---
title: "add-helm-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-helm-connector.md
depth: 5
in_degree: 3
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which the connector uses: Username and Password.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Credentials**: A [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the password.

## Add a Helm connectorDirect link to heading(add-a-helm-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Helm**.

3

In **Provider**, select **OCI Registry**.

4

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

5

In **Endpoint**, enter the URL of the registry in the format `oci://registry-host/namespace/chart-name`.

6

In **Authentication**, select **Username and Password**. Enter the **Username** as **Plain Text** or a secret, and then click **Create or Select** in **Password** to reference a secret.

7

Click **More options**. In **Connection**, the **Delegate selector** is **Any Delegate** by default. Optional: In **Metadata**, enter a **Description** and **Tags**. Go to for the fields.

8

Click **Create**. Harness tests the connection and saves the connector.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add an Artifactory connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-artifactory-connector.md): Connect to JFrog Artifactory.

| [Previous Add a Nexus connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-nexus-connector.md) | [Next Add a Jenkins connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-jenkins-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Helm connector lets Harness access a Helm chart OCI registry. Use it to add a Helm chart to the **Manifests** section of a service.