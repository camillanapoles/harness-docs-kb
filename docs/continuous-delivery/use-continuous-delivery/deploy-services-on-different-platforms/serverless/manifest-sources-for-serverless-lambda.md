---
title: "manifest-sources-for-serverless-lambda"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/manifest-sources-for-serverless-lambda.md
depth: 4
in_degree: 5
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to configure
- How to configure an manifest source
- How to use the for Serverless manifests
* * *

## Before you beginDirect link to heading(before-you-begin)

These configuration options appear when you add a manifest to a service with a **Deployment Type** of **Serverless Lambda**. Confirm these items:
- **Serverless Lambda service**: A Harness service whose deployment type is **Serverless Lambda**.
- **Git connector** \(Git sources\): Go to [Git connector settings reference](../../../../harness-platform/use-harness-platform/connectors/code-repositories/add-a-git-connector/git-connector-settings-reference.md) to create or select a connector.
- **AWS connector** \(S3 source\): Go to [Add an AWS connector](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-aws-connector.md) to create or select a connector.
* * *

## Manifest sourcesDirect link to heading(manifest-sources)

Select the store that holds your Serverless or SAM manifest, then complete the fields for that store.

### Git sourcesDirect link to heading(git-sources)

All Git-based sources use the same configuration parameters.

**Manifest source**

To select the Git connector:
1. In **Git Connector**, select or create your Git connector. Go to [Git connector settings reference](../../../../harness-platform/use-harness-platform/connectors/code-repositories/add-a-git-connector/git-connector-settings-reference.md) for connector settings.

**Manifest details**

To point Harness at the manifest files:
1. In **Manifest Identifier**, enter a name for the template.
2. In **Git Fetch Type**, select how you want to fetch the template.
3. In **Branch/Commit Id**, enter the branch name or commit Id.
4. In **File/Folder Path**, enter the path to the template from the root of the repository.

### AWS S3Direct link to heading(aws-s3)

Use these fields when the manifest is stored in an AWS S3 bucket.

To select the AWS connector:
1. In **AWS Connector**, select or create your AWS connector. Go to [Add an AWS connector](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-aws-connector.md) for connector settings.

To point Harness at the S3 object:
1. In **Manifest Identifier**, enter a name that identifies this Serverless manifest.
2. In **Region**, select the AWS region to use for the connection.
3. In **Bucket Name**, enter the AWS S3 bucket name.
4. In **File/Folder Path**, enter the path from the root of the bucket to the `serverless.yml` file.

**Zip layout for Serverless manifests**

Harness supports `.zip` files only. Keep the Serverless manifest files zipped inside a folder for Serverless V1, and at the root for Serverless V2.

### Harness File StoreDirect link to heading(harness-file-store)

You can store Serverless manifests in the Harness File Store and select that store when you add the manifest to the service.

Go to [Add inline manifests using File Store](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/add-inline-manifests-using-file-store.md) to create and reference File Store content.
* * *

## Next stepsDirect link to heading(next-steps)
- [Serverless Lambda deployments](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless.md): Deploy a Serverless Lambda function end to end.
- [Add inline manifests using File Store](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/add-inline-manifests-using-file-store.md): Store manifests in Harness instead of Git or S3.
- [Add an AWS connector](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-aws-connector.md): Configure AWS access for S3-backed manifests.

| [Previous Containerized step images](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-step-images.md) | [Next Serverless Framework image build](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-image-build.md) |

Last updated 20 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure a manifest source in your service when you deploy an AWS SAM or Serverless Lambda function. This topic describes the supported sources and their options.