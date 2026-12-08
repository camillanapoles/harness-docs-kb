---
title: "add-github-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-github-connector.md
depth: 5
in_degree: 7
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which are available: OAuth, GitHub Application, Personal Token, and Anonymous.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Credentials**: For **Personal Token**, a [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) that holds the token. For **GitHub Application**, a GitHub App and a [Harness file secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-file-secrets.md) that holds its private key.
- **GitHub permissions**: The credentials need the same permissions that a user needs to perform the same actions, such as read and clone access to the repositories.

## Add a GitHub connectorDirect link to heading(add-a-github-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **GitHub**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

Select the card for your GitHub deployment:
- **Cloud**: Connect to GitHub Cloud.
- **Enterprise**: Connect to GitHub Enterprise. In **Endpoint**, enter only the base URL, such as `https://github.company.com`.

5

In **Authentication**, select an option. Go to for the fields of each option.

6

In **Cloning**, set the **Connection Type**. The default is **HTTP**.

7

In **Resources**, enter the **Organization** and **Repository** to limit what the connector can access, and then enter a **Test Repository** that Harness uses to test the connection.

8

In **Connection**, set how Harness reaches GitHub. **Delegate** is **Off** by default. Turn it on to route traffic through a Harness Delegate. **Secure Tunnel** is **Disabled** by default. To use this connector with Harness Cloud build infrastructure, leave **Delegate** set to **Off**. Go to for the fields.

9

Optional: In **Metadata**, enter a **Description** and **Tags**.

10

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

Click **Connect** to open a new browser tab and authorize access to your GitHub account or organization.

Harness recommends a GitHub App, because it offers granular permissions and higher rate limits.

Field

Description

**Installation ID**

The ID at the end of the URL of the installed app, such as `https://github.com/settings/installations/INSTALLATION_ID`.

**App ID**

The ID on the **General** tab of the app in GitHub.

**Private Key**

A Harness file secret that holds the private key of the app.

To set up the app:
1. Create a GitHub App with **Any account** as the installation scope. Set **Commit statuses**, **Contents**, **Pull requests**, and **Webhooks** to **Read & write**, and set **Metadata** to **Read-only**. Clear **Active** under **Webhook**.
2. Install the app on your account or organization, and select the repositories that Harness needs.
3. Generate a private key, and then convert it to the format that Harness requires. Replace `<your-key>` with the name of your PEM file.
```
openssl pkcs8 -topk8 -inform PEM -outform PEM -in <your-key>.pem -out converted-github-app.pem -nocrypt
```
4. Store the converted key as a Harness file secret.

Go to [Creating a GitHub App](https://docs.github.com/en/developers/apps/creating-a-github-app) in the GitHub documentation for the steps in GitHub.

Harness authenticates with a personal access token.

**Username**

Your GitHub username. Enter it as **Plain Text**, or select the dropdown to reference a Harness secret.

**Personal Token**

A Harness secret that holds the personal access token. The token needs the `repo`, `user`, and `admin:repo_hook` scopes. For organizations with SAML single sign-on, authorize the token for SAML.

Harness connects without credentials. Use this option only for public repositories. Operations that need the GitHub APIs, such as webhook triggers and Git status updates, require an authenticated option.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add a GitLab connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-gitlab-connector.md): Connect to GitLab.

| [Previous Add a Git connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-git-connector.md) | [Next Add a GitLab connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-gitlab-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A GitHub connector lets Harness access your GitHub repositories. Use it to pull code and other files, such as Helm charts, Kubernetes manifests, and Terraform scripts.