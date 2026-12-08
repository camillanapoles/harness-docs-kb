---
title: "add-jenkins-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-jenkins-connector.md
depth: 5
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which the connector uses: Password.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Jenkins permissions**: The Jenkins user needs the **Overall: Read** and **Job: Build** permissions.
- **Credentials**: A [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the Jenkins password or API token.
- **SAML**: Harness does not support SAML authentication for Jenkins. If you use SAML, Okta, or two-factor authentication, use a Jenkins API token as the password.

## Add a Jenkins connectorDirect link to heading(add-a-jenkins-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Jenkins**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

In **Url**, enter the URL of the Jenkins controller, such as `https://jenkins.company.com`.

5

In **Choose your Authentication mechanism**, select **Password**. Go to for the fields.

6

In **Connection**, set the **Delegate selector**. The default is **Any Delegate**. Go to for the fields.

7

Optional: In **Metadata**, enter a **Description** and **Tags**.

8

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

The Jenkins connector uses password authentication. Harness authenticates with a Jenkins username and password or API token.

Field

Description

**Username**

The Jenkins username. Enter it as **Plain Text**, or select the dropdown to reference a Harness secret.

**Password**

A Harness secret that holds the password or Jenkins API token.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.

| [Previous Add a Helm connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-helm-connector.md) | [Next Code repositories](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Jenkins connector lets Harness access your Jenkins server. The **Jenkins** step in a CD stage uses it to run Jenkins jobs.