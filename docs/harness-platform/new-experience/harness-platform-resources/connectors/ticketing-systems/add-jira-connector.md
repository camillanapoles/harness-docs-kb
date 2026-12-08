---
title: "add-jira-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-jira-connector.md
depth: 5
in_degree: 5
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which are available: API Key and Personal Token.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Jira permissions**: The Jira account needs permission to view and update issues in the relevant projects. The **Administer Jira** project permission covers all required operations.
- **Credentials**: A [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the Jira API token or personal access token.

## Add a Jira connectorDirect link to heading(add-a-jira-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Jira**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

In **Endpoint**, enter the base URL of your Jira instance, such as `https://company.atlassian.net`.

5

In **Authentication**, select **API Key** or **Personal Token**. Go to for the fields of each option.

6

Optional: Expand **\+ More options**. In **Connection**, set the **Delegate selector**. In **Metadata**, enter a **Description** and **Tags**. Go to for the fields.

7

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

Harness authenticates with your Jira email and an API token.

Field

Description

**Username**

The full email address that you use to log in to Jira. Enter it as **Plain Text**, or select the dropdown to reference a Harness secret.

**Password**

A Harness secret that holds the Jira API token.

Harness authenticates with a Jira personal access token. Jira supports personal access tokens on Jira Server and Data Center only, not on Jira Cloud.

**Personal Token**

A Harness secret that holds the personal access token.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Jira approval step](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/jira-approval.md): Use the connector in a pipeline approval.

| [Previous Ticketing systems](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems.md) | [Next Add a ServiceNow connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-servicenow-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Jira connector lets Harness access your Jira instance. Use it to create and update Jira issues and to use them in [approval steps](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/jira-approval.md).