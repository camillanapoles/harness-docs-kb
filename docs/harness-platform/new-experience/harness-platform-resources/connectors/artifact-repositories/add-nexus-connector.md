---
title: "add-nexus-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-nexus-connector.md
depth: 5
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which are available: Username and Password, and Anonymous.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Nexus permissions**: The Nexus user needs read access to all repositories and access to the **Repository Browser** in the Nexus UI. For Docker repositories on Nexus 3, the user also needs a role with the `nx-repository-view-*_*_*` privilege.
- **Credentials**: A [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the Nexus password.
- **Supported formats**: Nexus 2.x supports Maven, npm, and NuGet. Nexus 3.x supports Docker, Maven, npm, and NuGet.

## Add a Nexus connectorDirect link to heading(add-a-nexus-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Nexus**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

In **Endpoint**, enter the URL of your Nexus server, such as `https://nexus3.dev.mycompany.io`.

5

In **Version**, select the version of your Nexus server.

6

In **Authentication**, select **Username and Password** or **Anonymous**. Go to for the fields of each option.

7

In **Connection**, set the **Delegate selector**. The default is **Any Delegate**. Go to for the fields.

8

Optional: In **Metadata**, enter a **Description** and **Tags**.

9

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

Harness authenticates with a Nexus user.

Field

Description

**Username**

The Nexus username. Enter it as **Plain Text**, or select the dropdown to reference a Harness secret.

**Password**

A Harness secret that holds the password.

Harness connects without credentials. Select this option only when your Nexus server allows anonymous access.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add a Docker connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md): Connect to a Docker registry.

| [Previous Add a Docker connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md) | [Next Add a Helm connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-helm-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Nexus connector lets Harness access your Nexus Repository Manager. Use it to pull Docker images, Maven, npm, and NuGet artifacts in pipelines.