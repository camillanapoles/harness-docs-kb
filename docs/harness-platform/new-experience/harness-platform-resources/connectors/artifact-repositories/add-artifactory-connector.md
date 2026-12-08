---
title: "add-artifactory-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-artifactory-connector.md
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
- **Artifactory permissions**: The Artifactory user needs read permission on all repositories. For Docker repositories, the user also needs permission to list images and tags and to pull images. Anonymous access requires a privileged user.
- **Credentials**: A [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the Artifactory password or access token.

## Add an Artifactory connectorDirect link to heading(add-an-artifactory-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Artifactory**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

In **Artifactory Repository URL**, enter the URL of your Artifactory server.

5

In **Authentication**, select **Username and Password** or **Anonymous**. Go to for the fields of each option.

6

In **Connection**, set how Harness reaches Artifactory. **Delegate** is **Off** by default. Turn it on to route traffic through a Harness Delegate. **Secure Tunnel** is **Disabled** by default. Go to for the fields.

7

Optional: In **Metadata**, enter a **Description** and **Tags**.

8

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

Harness authenticates with an Artifactory user.

Field

Description

**Username**

The Artifactory username. Enter it as **Plain Text**, or select the dropdown to reference a Harness secret.

**Password**

A Harness secret that holds the password or access token.

Harness connects without credentials. Select this option only when your Artifactory server allows anonymous access.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add a Docker connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md): Connect to a Docker registry.

| [Previous Artifact repositories](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories.md) | [Next Add a Docker connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

An Artifactory connector lets Harness access your cloud or on-prem JFrog Artifactory repositories. Use it to pull artifacts and Docker images in pipelines.