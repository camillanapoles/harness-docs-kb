---
title: "saving-cache"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md
depth: 5
in_degree: 19
out_degree: 14
images_b64: 0
---
## S3 bucket and AWS connector requirementsDirect link to heading(s3-bucket-and-aws-connector-requirements)

You need:
- A dedicated S3 bucket for your Harness CI cache operations.
You must use a dedicated bucket for your Harness CI cache operations. Do not save files to the bucket manually. The Restore Cache operation will fail if the bucket includes any files that do not have a Harness cache key.
- An [AWS connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-aws-connector.md) with read/write access to your S3 bucket.
 - Adjustments to delegate, build infrastructure, and other settings can be required for certain AWS permissions configurations, such as IRSA or ARN. For details, go to the [AWS connector settings reference](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/aws-connector-settings-reference.md) and [Add an AWS connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-aws-connector.md).
The **Save Cache to S3** step does not work on Windows platforms using AWS cross-account roles. [This is an AWS limitation.](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/windows_task_IAM_roles.md) For a workaround, go to the [CI knowledge base](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/s3-cache-windows-cross-account.md).
- An optional [lifecycle configuration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.md), if you want to automatically delete old cache data from your S3 bucket.

Here is an example of an S3 cache bucket policy:

```
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowS3BucketAccess",
      "Effect": "Allow",
      "Action": [
        "s3:PutObject",
        "s3:GetObject",
        "s3:ListBucket",
        "s3:DeleteObject"
      ],
      "Resource": [
        "arn:aws:s3:::your-s3-bucket/*",
        "arn:aws:s3:::your-s3-bucket"
      ]
    },
    {
      "Sid": "AllowDescribeRegions",
      "Effect": "Allow",
      "Action": "ec2:DescribeRegions",
      "Resource": "*"
    }
  ]
}
```
### Caching with bucket encryption policiesDirect link to heading(caching-with-bucket-encryption-policies)

If your bucket enforces an encryption policy that denies uploads without a specific encryption type, you must add a **stage variable** named `PLUGIN_ENCRYPTION`. Set the value to match the encryption type required by your bucket policy.

If your bucket policy requires AES256, set the stage variable `PLUGIN_ENCRYPTION` to `AES256`, as shown below:

If your bucket requires KMS encryption, set the value to `aws:kms` instead:

You must use the exact encryption value specified in your bucket policy \(for example, AES256, aws:kms, or another custom value\). Using an incorrect value causes Save Cache to S3 steps to fail with **AccessDenied** errors.

The following is an example bucket policy that requires encryption:

### Caching with non-private ACLDirect link to heading(caching-with-non-private-acl)

If your bucket's ACL is set to something other than `private` \(such as blank, `bucket-owner-full-control`, or something else\), then you must add a [stage variable](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) named `PLUGIN_ACL`. Set the value to the relevant ACL value.

The default value for `PLUGIN_ACL` is `private`, so if your bucket's ACL is something other than `private`, you must set this environment variable accordingly.

## Add the save cache to S3 stepDirect link to heading(add-the-save-cache-to-s3-step)

Add the **Save Cache to S3** step after steps that build and test your code, as shown in this diagram:

Here is a YAML example of a **Save Cache to S3** step.

### Avoiding prefix collisions during restoreDirect link to heading(avoiding-prefix-collisions-during-restore)

To prevent prefix collisions and ensure successful cache restoration, use the feature flag `PLUGIN_STRICT_KEY_MATCHING` \(default: `true`\).
- Strict Mode \(Default\): Only restores from exact key matches, preventing unexpected collisions and ensuring accurate cache restoration.
- Flexible Mode \(PLUGIN\_STRICT\_KEY\_MATCHING=false\): Processes all entries that start with the specified prefix, which may result in multiple paths being restored.

Using Flexible Mode \(i.e., setting `PLUGIN_STRICT_KEY_MATCHING` to **false**\) may result in unexpected behavior as multiple paths might be restored. The recommended setting is **true**.

Additional Recommendations:

**Key Naming**: Avoid using cache keys where one key is a prefix of another. Ensure cache key templates are distinct to prevent collisions.

**Bucket Cleanup**: If collisions occur, clean up the problematic entries in the S3 bucket by removing folders with the duplicated key structure.

### Save Cache to S3 step settingsDirect link to heading(save-cache-to-s3-step-settings)

The **Save Cache to S3** step has the following settings. Depending on the stage's build infrastructure, some settings might be unavailable or optional. Settings specific to containers, such as **Set Container Resources**, are not applicable when using the step in a stage with VM or Harness Cloud build infrastructure.

**Name**

Enter a name summarizing the step's purpose. Harness automatically assigns an **Id** \([Entity Identifier Reference](../../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md)\) based on the **Name**. You can change the **Id**.

**AWS Connector**

The Harness AWS connector to use when saving the cache to S3. The AWS IAM roles and policies associated with the account used in the Harness AWS Connector must be able to write to S3.

This step supports AWS connectors using **AWS access key**, **Assume Role on Delegate \(IAM\)**, and **IRSA** authentication methods *without* cross-account access \(ARN/STS\).

and build infrastructure settings. The service account to be used for uploading to S3 must be specified in the delegate YAML and in the in the stage's build infrastructure settings.

This step *does not* support AWS connectors that have enabled cross-account access \(ARN/STS\) for any authentication method.

These pages cover roles, permissions, and configuration for AWS connectors:
- [Add an AWS connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-aws-connector.md)
- [AWS connector settings reference](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/aws-connector-settings-reference.md).

**Region**

Define the AWS region to use when saving the cache, such as the AWS region you selected when you created the AWS S3 bucket. Go to the AWS documentation for more details:
- [Creating, configuring, and working with Amazon S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/user-guide/create-configure-bucket.md)
- [Pushing a Docker image to an Amazon ECR repository](https://docs.aws.amazon.com/AmazonECR/latest/userguide/docker-push-ecr-image.md)

**Bucket**

The AWS S3 bucket where you want to save the cache.

**Key**

The key to identify the cache.

You can use the checksum macro to create a key based on a file's checksum, for example: `myApp-{{ checksum filePath1 }}`

With this macro, Harness checks if the key exists and compares the checksum. If the checksum matches, then Harness does not save the cache. If the checksum is different, then Harness saves the cache.

The backslash character is not allowed as part of the checksum value here. This is a limitation of the Go language \(golang\) template. You must use a forward slash instead.
- Incorrect format: `cache-{{ checksum ".\src\common\myproj.csproj" }`
- Correct format: `cache-{{ checksum "./src/common/myproj.csproj" }}`

**Source Paths**

A list of the files/folders to cache. Add each file/folder separately.

**Endpoint URL**

Endpoint URL for S3-compatible providers. This setting is not needed for AWS.

**Archive Format**

Select the archive format. The default archive format is Tar.

**Override Cache**

Select this option if you want to override the cache if a cache with a matching **Key** already exists.

By default, the **Override Cache** option is set to false \(unselected\).

**Path Style**

If unselected, the step uses Virtual Hosted Style for paths, such as `http://bucket.host/key`. If selected, the step uses Path Style, such as `http://host/bucket/key`.

For MinIO, you must use Path Style. Make sure **Path Style** is true \(selected\).

By default, **Path Style** is false \(unselected\).

**Run as User**

Specify the user ID to use to run all processes in the pod if running in containers. Go to [Set the security context for a pod](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-the-security-context-for-a-pod) for more details.

**Set Container Resources**

Maximum resources limits for the resources used by the container at runtime:
- **Limit Memory:** Maximum memory that the container can use. You can express memory as a plain integer or as a fixed-point number with the suffixes `G` or `M`. You can also use the power-of-two equivalents, `Gi` or `Mi`. Do not include spaces when entering a fixed value. The default is `500Mi`.
- **Limit CPU:** The maximum number of cores that the container can use. CPU limits are measured in CPU units. Fractional requests are allowed. For example, you can specify one hundred millicpu as `0.1` or `100m`. The default is `400m`. Go to [Resource units in Kubernetes](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#resource-units-in-kubernetes) for more details.

**Timeout**

Set the timeout limit for the step. Once the timeout limit is reached, the step fails and pipeline execution continues. To set skip conditions or failure handling for steps, go to:
- [Step Skip Condition settings](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md)
- [Step Failure Strategy settings](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md)

### Set shared paths for cache locations outside the stage workspaceDirect link to heading(set-shared-paths-for-cache-locations-outside-the-stage-workspace)

Steps in the same stage share the same , which is `/harness`. If your steps need to use data in locations outside the stage workspace, you must specify these as . This is required if you want to cache directories outside `/harness`. For example:

## Add the restore cache from S3 stepDirect link to heading(add-the-restore-cache-from-s3-step)

Add the **Restore Cache From S3** step before steps that build and test your code, as shown in the following diagram:

Here is a YAML example of a **Restore Cache From S3** step.

The `key` value in this step must match the `key` value in your **Save Cache to S3** step.

### Restore Cache from S3 step settingsDirect link to heading(restore-cache-from-s3-step-settings)

The **Restore Cache from S3** step has the following settings. Depending on the stage's build infrastructure, some settings might be unavailable or optional. Settings specific to containers, such as **Set Container Resources**, are not applicable when using the step in a stage with VM or Harness Cloud build infrastructure.

The Harness Connector to use when restoring the cache from AWS S3. If your pipeline also has a **Save Cache to S3** step, these steps typically use the same connector.

The AWS IAM roles and policies associated with the account used in the Harness AWS Connector must be able to read from S3.

These pages cover roles and permissions for AWS connectors:

The relevant AWS region. If your pipeline also has a **Save Cache to S3** step, the region is typically the same for both steps.

The AWS S3 bucket where the target cache is saved. If your pipeline also has a **Save Cache to S3** step, the bucket is typically the same for both steps.

The key identifying the cache that you want to retrieve. If your pipeline also has a **Save Cache to S3** step, the key value must be the same to restore the previously-saved cache.

Endpoint URL for S3-compatible providers. This is not needed for AWS.

**Fail if Key Doesn't Exist**

Select this option to fail the step if the specified **Key** does not exist.

By default, this option is set to false \(unselected\).

## Go, Node, and Maven cache key and path requirementsDirect link to heading(go-node-and-maven-cache-key-and-path-requirements)

There are specific requirements for cache keys and paths for Go, Node.js, and Maven.

[Go](https://go.dev/) pipelines must reference `go.sum` for `spec.key` in **Save Cache to S3** and **Restore Cache From S3** steps, for example:

`spec.sourcePaths` must include `/go/pkg/mod` and `/root/.cache/go-build` in the **Save Cache to S3** step, for example:

[npm](https://www.npmjs.com/) pipelines must reference `package-lock.json` for `spec.key` in **Save Cache to S3** and **Restore Cache From S3** steps, for example:

[Yarn](https://yarnpkg.com/) pipelines must reference `yarn.lock` for `spec.key` in **Save Cache to S3** and **Restore Cache From S3** steps, for example:

`spec.sourcePaths` must include `node_modules` in the **Save Cache to S3** step, for example:

[Maven](https://maven.apache.org/) pipelines must reference `pom.xml` for `spec.key` in **Save Cache to S3** and **Restore Cache From S3** steps, for example:

`spec.sourcePaths` must include `/root/.m2` in the **Save Cache to S3** step, for example:

## Caching in multi-stage pipelinesDirect link to heading(caching-in-multi-stage-pipelines)

Because each stage runs in an isolated environment, you can use caching to pass data from one stage to the next.

The following diagram illustrates cache usage across two stages.

## Caching in parallel or concurrent stagesDirect link to heading(caching-in-parallel-or-concurrent-stages)

If you have multiple stages that run in parallel, **Save Cache** steps might encounter errors when they attempt to save to the same cache location concurrently. To prevent conflicts with saving caches from parallel runs, you need to skip the **Save Cache** step in *all except one* of the parallel stages.

This is necessary for any [looping strategy](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) that causes stages to run in parallel, either literal parallel stages or matrix/repeat strategies that generate multiple instances of a stage.

To skip the **Save Cache** step in all except one parallel stage, add the following [conditional execution](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md) to the **Save Cache** step\(s\):
1. Edit the **Save Cache** step, and select the **Advanced** tab.
2. Expand the **Conditional Execution** section.
3. Select **Execute this step if the stage execution is successful thus far**.
4. Select **And execute this step only if the following JEXL condition evaluates to True**.
5. For the JEXL condition, enter `<+strategy.iteration> == 0`.

Add the following `when` definition to the end of your **Save Cache** step.

This `when` definition causes the step to run only if *both* of the following conditions are met:
- `stageStatus: Success`: Execute this step if the stage execution is successful thus far.
- `condition: <+strategy.iteration> == 0`: Execute this step if the JEXL expression evaluates to true.

The JEXL expression `<+strategy.iteration> == 0` references the looping strategy's iteration index value assigned to each stage. The iteration index value is a zero-indexed value appended to a step or stage's identifier when it runs in a [looping strategy](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md). Although the stages run concurrently, each concurrent instance has a different index value, starting from `0`. By limiting the **Save Cache** step to run on the `0` stage, it only runs in one of the concurrent instances.

## Caching in cloned pipelinesDirect link to heading(caching-in-cloned-pipelines)

When you clone a pipeline that has Save/Restore Cache steps, cache keys generated by the cloned pipeline use the original pipeline's cache key as a prefix. For example, if the original pipeline's cache key is `some-cache-key`, the cloned pipeline's cache key is `some-cache-key2`. This can cause problems if the Restore Cache step in the original pipeline looks for caches with the matching cache key prefix and pulls the caches for both pipelines.

To prevent this issue, Harness can add separators \(`/`\) to your S3 cache keys to prevent accidental prefix matching and pulling incorrect caches from cloned pipelines. To enable the separator, add this [stage variable](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md): `PLUGIN_ENABLE_SEPARATOR: true`.

If you do not enable the separator, make sure your cloned pipelines to avoid the prefix matching issue.

## Troubleshoot cachingDirect link to heading(troubleshoot-caching)

Go to the [CI Knowledge Base](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for questions and issues related to caching, data sharing, dependency management, workspaces, shared paths, and more. For example:
- [Save Cache to S3 does not work with Windows platforms with cross-account roles.](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/s3-cache-windows-cross-account.md)
- [S3 cache AccessDenied with IRSA on EKS.](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/s3-cache-irsa-access-denied.md)
| [Previous Save and Restore Cache from Harness](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/save-restore-cache-in-harness.md) | [Next Save and Restore Cache from GCS](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md) |

Last updated 5 days ago

Was this helpful?
```
 stages:
  - stage:
    identifier: upload_encrypted_s3
    name: Upload to Encrypted S3
    type: CI
    spec:
     cloneCodebase: true
     caching:
      enabled: true
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
     execution:
      steps:
       - step:
         identifier: save_cache_s3
         name: Save Cache to S3
         type: SaveCacheS3
         spec:
          connectorRef: YOUR_AWS_CONNECTOR
          bucket: YOUR_S3_BUCKET
          region: AWS_REGION
          key: YOUR_CACHE_KEY
          sourcePaths:
           - node_modules/
    variables:
     - name: PLUGIN_ENCRYPTION
      type: String
      description: Encryption type for plugin
      value: AES256
```
```
    variables:
     - name: PLUGIN_ENCRYPTION
      type: String
      description: Encryption type for plugin
      value: aws:kms
```
```
{
 "Version": "2012-10-17",
 "Statement": [{
  "Effect": "Deny",
  "Action": "s3:PutObject",
  "Resource": "arn:aws:s3:::your-bucket/*",
  "Condition": {
   "StringNotEquals": {
    "s3:x-amz-server-side-encryption": ["AES256", "aws:kms"]
   }
  }
 }]
}
```
```
       - step:
         type: SaveCacheS3
         name: Save Cache to S3
         identifier: Save_Cache_to_S3
         spec:
          connectorRef: AWS_Connector
          region: us-east-1
          bucket: your-s3-bucket
          key: cache-{{ checksum filePath1 }} # example cache key based on file checksum
          sourcePaths:
           - directory1 # example first directory to cache
           - directory2 # example second directory to cache
          archiveFormat: Tar
...
```
```
 stages:
  - stage:
    spec:
     sharedPaths:
      - /example/path # directory outside workspace to share between steps
```
```
       - step:
         type: RestoreCacheS3
         name: Restore Cache From S3
         identifier: Restore_Cache_From_S3
         spec:
          connectorRef: AWS_Connector
          region: us-east-1
          bucket: your-s3-bucket
          key: cache-{{ checksum filePath1 }} # example cache key based on file checksum
          archiveFormat: Tar
...
```
```
         spec:
          key: cache-{{ checksum "go.sum" }}
```
```
         spec:
          sourcePaths:
           - /go/pkg/mod
           - /root/.cache/go-build
```
```
         spec:
          key: cache-{{ checksum "package-lock.json" }}
```
```
         spec:
          key: cache-{{ checksum "yarn.lock" }}
```
```
         spec:
          sourcePaths:
           - node_modules
```
```
         spec:
          key: cache-{{ checksum "pom.xml" }}
```
```
         spec:
          sourcePaths:
           - /root/.m2
```
```
       - step:
         ...
         when:
          stageStatus: Success ## Execute this step if the stage execution is successful thus far.
          condition: <+strategy.iteration> == 0 ## And execute this step if this JEXL condition evaluates to true
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can use caching to share data cross stages or run pipelines faster by reusing the expensive fetch operation data from previous builds.
- Consider using [Cache Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md), a [Harness CI Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/harness-ci-intelligence.md) feature, to automatically cache and restore software dependencies with no extra configuration.
- For S3 options \(path-style access or encrypted buckets such as AES256/KMS\), configure **stage variables**. These variables are injected into all steps and therefore apply to **both Cache Intelligence and explicit S3 cache steps**.
Go to for details and examples.

You can cache data to an AWS S3 bucket in one stage using the **Save Cache to S3** step, and restore it in the same stage or a following stage using the **Restore Cache From S3** step. You cannot share access credentials or other [Text Secrets](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) across stages.

This topic explains how to configure the **Save Cache to S3** and **Restore Cache From S3** steps in Harness CI. This is one of several [caching options offered by Harness](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/share-ci-data-across-steps-and-stages.md).