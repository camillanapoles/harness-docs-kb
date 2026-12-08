---
title: "add-a-spot-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-spot-connector.md
depth: 5
in_degree: 3
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Spot credentials**: The Spot account ID and API token for your Spot account. Go to [Spot API authentication](https://docs.spot.io/api/#section/Authentication) to create a token. Create a [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) for the API token before you start.
- **Delegate**: A Harness Delegate that can reach your Spot account. The delegate runs the deployment tasks for your Spot cloud. Go to [Install a Kubernetes delegate](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-kubernetes-delegate.md) to install one.

## Add a Spot connectorDirect link to heading(add-a-spot-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Spot**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

In **Account ID**, enter your Spot account ID as plain text, or select a secret.

5

In **API Token**, click **Create or Select** to create a secret or select an existing one.

6

In **Connection**, turn on **Delegate** to route traffic through your Harness Delegate. Harness needs your delegate when it deploys to your Spot cloud.

7

Optional: In **Metadata**, enter a **Description** and **Tags**. Separate tags with commas or press Enter. Use the format `key:value` for object entries.

8

Click **Create**. The connector appears in **Connectors**.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.

| [Previous Add a Kubernetes cluster connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-kubernetes-cluster-connector.md) | [Next Add a Tanzu connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-tanzu-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Spot connector lets Harness authenticate to your Spot account. Use it to deploy to Spot Elastigroups.