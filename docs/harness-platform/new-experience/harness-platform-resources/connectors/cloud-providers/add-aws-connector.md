---
title: "add-aws-connector"
path: /harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-aws-connector.md
depth: 5
in_degree: 13
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- Which are available: AWS Access Key, Assume Role on Delegate \(IAM\), IRSA, and OIDC.

## Before you beginDirect link to heading(before-you-begin)
- **Permissions**: Create and edit permissions on connectors at the scope where you add the connector.
- **AWS credentials**: An access key and secret key stored as [Harness secrets](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md), an IAM role ARN, or a Harness Delegate that runs in AWS with an IAM role.
- **IAM permissions**: The IAM user or role needs permissions for the AWS services that your pipelines use.

## Add an AWS connectorDirect link to heading(add-an-aws-connector)

1

Go to **General Settings** -> **Connectors**.

2

Click **Create connector**, and then select **AWS**.

3

In **Name**, enter a name for the connector. Harness suggests an **Id** based on the name. To change it, click the pencil icon.

4

In **Credential Type**, select an option. The default is **AWS Access Key**. Go to for the fields of each option.

5

Optional: Expand **\+ More options**. In **Connection**, set the **Delegate selector**. In **Metadata**, enter a **Description** and **Tags**. Go to for the fields.

6

Click **Create**. Harness tests the connection and saves the connector.

## Authentication optionsDirect link to heading(authentication-options)

Harness uses an access key and secret key.

Field

Description

**Access Key**

The AWS access key ID. Enter it as **Plain Text**, or select the dropdown to reference a Harness secret.

**Secret Key**

A Harness secret that holds the AWS secret access key.

**Session Key**

Optional. A Harness secret that holds the session token for temporary credentials.

Harness uses the IAM role of the delegate that runs in AWS. No access key is stored in Harness. In **\+ More options** -> **Connection**, set the **Delegate selector** to choose the delegate.

Harness uses the IAM role that is attached to the Kubernetes service account of a delegate that runs in Amazon EKS. No access key is stored in Harness. In **\+ More options** -> **Connection**, set the **Delegate selector** to choose the delegate.

Harness exchanges an OIDC token for temporary credentials. No secret is stored in Harness.

**IAM Role**

The Amazon Resource Name \(ARN\) of the IAM role that Harness assumes.

The following settings are common to all credential types.

**Enable cross-account access \(STS Role\)**

Set to **True** to assume a role in another AWS account, and then enter the **Cross account role ARN**. The default is **False**. This option does not appear for **OIDC**.

**Test Region**

The AWS region that Harness uses to test the connector.

**Backoff strategy type**

How Harness retries a throttled AWS request: **Fixed Delay**, **Equal Jitter**, or **Full Jitter**.

## Authentication for Amazon ECR private repositoriesDirect link to heading(authentication-considerations-for-amazon-ecr-private-repositories)

To configure a [Docker connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md) to pull images from an Amazon ECR private repository, provide a username and password for authentication. According to the [AWS documentation](https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry_auth.md#registry-auth-token), the authentication token that the `aws ecr get-login-password` command returns is valid for 12 hours. To maintain uninterrupted access, update the connector with a new token every 12 hours. This requirement applies only to private ECR repositories. For public ECR repositories, you can use anonymous access.

## Next stepsDirect link to heading(next-steps)
- [Create and manage connectors](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/manage.md): Test, edit, and delete connectors.
- [Add a Kubernetes cluster connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-kubernetes-cluster-connector.md): Connect to Amazon EKS as a Kubernetes cluster.

| [Previous Cloud providers](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers.md) | [Next Add a Microsoft Azure connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-microsoft-azure-connector.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

An AWS connector lets Harness authenticate to your AWS account. Use it to pull artifacts, provision infrastructure, and deploy to AWS services.