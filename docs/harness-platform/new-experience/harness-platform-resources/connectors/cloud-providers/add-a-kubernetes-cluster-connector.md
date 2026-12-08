---
title: "add-a-kubernetes-cluster-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-kubernetes-cluster-connector.md
depth: 5
in_degree: 9
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- How works, and which Credentials methods are available.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **Delegate**: A Harness Delegate that can reach the cluster. Go to [Install a Kubernetes delegate](../../../../../harness-platform/new-experience/harness-platform-resources/delegates/install-a-delegate/install-kubernetes-delegate.md) to install one.
- **Cluster credentials**: For **Credentials**, the cluster endpoint and one set of credentials stored as [Harness secrets](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md).

## Add a Kubernetes cluster connectorDirect link to heading(add-a-kubernetes-cluster-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **Kubernetes**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

In **Choose your Authentication mechanism**, select **Credentials** or **Inherit**. Go to for the fields of each option.

5

In **Connection**, set the **Delegate selector**. The default is **Any Delegate**. To route the connector tasks to specific delegates, clear the default and enter delegate tags. Go to for the fields.

6

Optional: In **Metadata**, enter a **Description** and **Tags**.

7

Click **Create**. Harness tests the connection using the delegates that you selected.

## Authentication optionsDirect link to heading(authentication-options)

Select **Inherit** when a Harness Delegate runs in the target cluster. This is the simplest option.

The delegate uses the Kubernetes service account of its own pod and the in-cluster API endpoint. Harness does not store any credentials. To use it:
1. Install the delegate in the target cluster.
2. Make sure the service account of the delegate pod has the permissions that your pipelines need.
3. In **Connection**, set the **Delegate selector** to select that delegate.

Select **Credentials**, enter the **Endpoint** \(the Kubernetes API server URL\), and then select **Username and Password**.

Field

Description

**Username**

The cluster username. Enter it as **Plain Text**, or select the dropdown to reference a Harness secret.

**Password**

A Harness secret that holds the cluster password.

Select **Credentials**, enter the **Endpoint** \(the Kubernetes API server URL\), and then select **Service Account**.

**Service Account Token**

A Harness secret that holds the decoded service account token.

**CA Certificate**

Optional. A Harness secret that holds the certificate authority certificate.

Select **Credentials**, enter the **Endpoint** \(the Kubernetes API server URL\), and then select **Client Key Certificate**.

**Client Certificate**

A Harness secret that holds the client certificate.

**Client Key**

A Harness secret that holds the client key.

**Client Key Algorithm**

The algorithm used to create the key. Select it from the dropdown.

**Client Key Passphrase**

Optional. A Harness secret that holds the passphrase of the key.

Select **Credentials**, enter the **Endpoint** \(the Kubernetes API server URL\), and then select **OpenID Connect**. The values come from your OIDC provider.

**OIDC Issuer URL**

The issuer URL of the provider authentication server.

**OIDC Username**

The login of a user assigned to the provider app. Enter it as **Plain Text**, or select the dropdown to reference a Harness secret.

**OIDC Client Id**

A Harness secret that holds the public identifier of the client.

**OIDC Password**

A Harness secret that holds the password of the user.

**Client Secret**

Optional. A Harness secret that holds the client secret.

**OIDC Scopes**

Optional. The scopes to request, separated by spaces.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add an AWS connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-aws-connector.md): Connect to AWS services.

| [Previous Add a Google Cloud Platform \(GCP\) connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-gcp-connector.md) | [Next Add a Spot connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-spot-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Kubernetes cluster connector lets Harness connect to a Kubernetes cluster on any platform. Use it to deploy workloads and to run build infrastructure.