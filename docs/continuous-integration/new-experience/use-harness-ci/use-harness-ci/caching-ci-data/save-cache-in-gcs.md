---
title: "save-cache-in-gcs"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md
depth: 5
in_degree: 17
out_degree: 13
images_b64: 0
---
## GCP connector and GCS bucket requirementsDirect link to heading(gcp-connector-and-gcs-bucket-requirements)

You need a dedicated GCS bucket for your Harness cache operations. Do not save files to the bucket manually. The Restore Cache operation fails if the bucket includes any files that do not have a Harness cache key.

You need a [GCP connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/gcs-connector-settings-reference.md) that authenticates through a GCP service account key. To do this:
1. In GCP, create an IAM service account. Note the email address generated for the IAM service account; you can use this to identify the service account when assigning roles.
2. Assign the required GCS roles to the service account, as described in the .
3. Generate a JSON-formatted service account key.
4. In the GCP connector's **Details**, select **Specify credentials here**, and then provide the service account key for authentication. For more information, go to **Store service account keys as Harness secrets** in the .

## Add save and restore cache stepsDirect link to heading(add-save-and-restore-cache-steps)
1. Go to the pipeline and stage where you want to add the **Save Cache to GCS** step.
2. Select **Add Step**, select **Add Step** again, and then select **Save Cache to GCS** in the Step Library.
3. Configure the .
4. Select **Apply changes** to save the step.
5. Go to the stage where you want to add the **Restore Cache from GCS** step.
6. Select **Add Step**, select **Add Step** again, and then select **Restore Cache from GCS** in the Step Library.
7. Configure the . The bucket and key must correspond with the bucket and key settings in the **Save Cache to GCS** step.
8. Select **Apply changes** to save the step, and then select **Save** to save the pipeline.

To add a **Save Cache to GCS** step in the YAML editor, add a `type: SaveCacheGCS` step, then define the . The following are required:
- `connectorRef` The GCP connector ID.
- `bucket`: The GCS cache bucket name.
- `key`: The GCS cache key to identify the cache.
- `sourcePaths`: Files and folders to cache. Specify each file or folder separately.
- `archiveFormat`: The archive format. The default format is `Tar`.

Here is an example of the YAML for a **Save Cache to GCS** step.

To add a **Restore Cache from GCS** step in the YAML editor, add a `type: RestoreCacheGCS` step, and then define the . The following settings are required:
- `connectorRef` The GCP connector ID.
- `bucket`: The GCS cache bucket name. This must correspond with the Save Cache to GCS `bucket`.
- `key`: The GCS cache key to identify the cache. This must correspond with the Save Cache to GCS `key`.
- `archiveFormat`: The archive format, corresponding with the Save Cache to GCS `archiveFormat`.

Here is an example of the YAML for a **Restore Cache from GCS** step.

### Avoiding prefix collisions during restoreDirect link to heading(avoiding-prefix-collisions-during-restore)

To prevent prefix collisions and ensure successful cache restoration, use the feature flag `PLUGIN_STRICT_KEY_MATCHING` \(default: `true`\).
- Strict Mode \(Default\): Only restores from exact key matches, preventing unexpected collisions and ensuring accurate cache restoration.
- Flexible Mode \(PLUGIN\_STRICT\_KEY\_MATCHING=false\): Processes all entries that start with the specified prefix, which may result in multiple paths being restored.

Using Flexible Mode \(i.e., setting `PLUGIN_STRICT_KEY_MATCHING` to **false**\) may result in unexpected behavior as multiple paths might be restored. The recommended setting is **true**.

Additional Recommendations:

**Key Naming**: Avoid using cache keys where one key is a prefix of another. Ensure cache key templates are distinct to prevent collisions.

**Bucket Cleanup**: If collisions occur, clean up the problematic entries in the GCS bucket by removing folders with the duplicated key structure.

### GCS save and restore cache step settingsDirect link to heading(gcs-save-and-restore-cache-step-settings)

The **Save Cache to GCS** and **Restore Cache from GCS** steps have the following settings. Depending on the stage's build infrastructure, some settings might be unavailable or optional. Settings specific to containers, such as **Set Container Resources**, are not applicable when using these steps in a stage with VM or Harness Cloud build infrastructure.

**Name**

Enter a name summarizing the step's purpose. Harness automatically assigns an **Id** \([Entity Identifier Reference](../../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md)\) based on the **Name**. You can change the **Id**.

**GCP Connector**

The Harness connector for the GCP account where you want to save or retrieve a cache. Go to [Google Cloud Platform \(GCP\) connector settings reference](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/gcs-connector-settings-reference.md) for more details.

This step supports GCP connectors that use access key authentication. It does not support GCP connectors that inherit delegate credentials.

**Bucket**

The name of the target GCS bucket. In the **Save Cache to GCS** step, this is the bucket where you want to save the cache. In the **Restore Cache from GCS** step, this is the bucket containing the cache you want to retrieve.

**Key**

The key identifying the cache.

You can use the checksum macro to create a key based on a file's checksum, for example: `myApp-{{ checksum "path/to/file" }}` or `gcp-{{ checksum "package.json" }}`. The result of the checksum macro is concatenated to the leading string.

In the **Save Cache to GCS** step, Harness checks if the key exists and compares the checksum. If the checksum matches, then Harness does not save the cache. If the checksum is different, then Harness saves the cache.

The backslash character is not allowed as part of the checksum value here. This is a limitation of the Go language \(golang\) template. You must use a forward slash instead.
- Incorrect format: `cache-{{ checksum ".\src\common\myproj.csproj" }`
- Correct format: `cache-{{ checksum "./src/common/myproj.csproj" }}`

**Archive Format**

Select the archive format. The default archive format is Tar.

**Source Paths**

Only for the **Save Cache to GCS** step. Provide a list of the files/folders to cache. Add each file/folder separately.

**Override Cache**

Only for the **Save Cache to GCS** step. Select this option if you want to override the cache if a cache with a matching **Key** already exists. The default is false \(unselected\).

**Fail if Key Doesn't Exist**

Only for the **Restore Cache from GCS** step. Select this option if you want the restore step to fail if the specified **Key** does not exist. The default is false \(unselected\).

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

## Go, Node, and Maven cache key and path requirementsDirect link to heading(go-node-and-maven-cache-key-and-path-requirements)

There are specific requirements for cache keys and paths for Go, Node.js, and Maven.

[Go](https://go.dev/) pipelines must reference `go.sum` for `spec.key` in **Save Cache to GCS** and **Restore Cache From GCS** steps, for example:

`spec.sourcePaths` must include `/go/pkg/mod` and `/root/.cache/go-build` in the **Save Cache to GCS** step, for example:

[npm](https://www.npmjs.com/) pipelines must reference `package-lock.json` for `spec.key` in **Save Cache to GCS** and **Restore Cache From GCS** steps, for example:

[Yarn](https://yarnpkg.com/) pipelines must reference `yarn.lock` for `spec.key` in **Save Cache to GCS** and **Restore Cache From GCS** steps, for example:

`spec.sourcePaths` must include `node_modules` in the **Save Cache to GCS** step, for example:

[Maven](https://maven.apache.org/) pipelines must reference `pom.xml` for `spec.key` in **Save Cache to GCS** and **Restore Cache From GCS** steps, for example:

`spec.sourcePaths` must include `/root/.m2` in the **Save Cache to GCS** step, for example:

## Cache step placement in single or multiple stagesDirect link to heading(cache-step-placement-in-single-or-multiple-stages)

The placement and sequence of the save and restore cache steps depends on how you are using caching in a pipeline.

### Single-stage cachingDirect link to heading(single-stage-caching)

If you use caching to optimize a single stage, the **Restore Cache from GCS** step occurs before the **Save Cache to GCS** step.

This YAML example demonstrates caching within one stage. At the beginning of the stage, the cache is restored so the cached data can be used for the build steps. At the end of the stage, if the cached files changed, updated files are saved to the cache bucket.

### Multi-stage cachingDirect link to heading(multi-stage-caching)

Stages run in isolated workspaces, so you can use caching to pass data from one stage to the next.

If you use caching to share data across stages, the **Save Cache to GCS** step occurs in the stage where you create the data you want to cache, and the **Restore Cache from GCS** step occurs in the stage where you want to load the previously-cached data.

The following diagram illustrates caching across two stages.

This YAML example demonstrates how to use caching across two stages. The first stage creates a cache bucket and saves the cache to the bucket, and the second stage retrieves the previously-saved cache.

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

To prevent this issue, Harness can add separators \(`/`\) to your GCS cache keys to prevent accidental prefix matching and pulling incorrect caches from cloned pipelines. To enable the separator, add this [stage variable](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md): `PLUGIN_ENABLE_SEPARATOR: true`.

If you do not enable the separator, make sure your cloned pipelines to avoid the prefix matching issue.

## Cache step logsDirect link to heading(cache-step-logs)

You can observe and review build logs on the [Build details page](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md).

Save Cache to GCS logsRestore Cache from GCS logs

## Troubleshoot cachingDirect link to heading(troubleshoot-caching)

Go to the [CI Knowledge Base](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for questions and issues related to caching, data sharing, dependency management, workspaces, shared paths, and more. For example:
| [Previous Save and Restore Cache from S3](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md) | [Next Save and Restore Cache from Azure Blob Storage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-azure.md) |

Last updated 5 days ago

Was this helpful?
```
       - step:
         type: SaveCacheGCS
         name: Save Cache to GCS_1
         identifier: SaveCachetoGCS_1
         spec:
          connectorRef: account.gcp
          bucket: ci_cache
          key: gcs-{{ checksum filePath1 }} # example cache key based on file checksum
          sourcePaths:
           - directory1 # example first directory to cache
           - directory2 # example second directory to cache
          archiveFormat: Tar
```
```
       - step:
         type: RestoreCacheGCS
         name: Restore Cache From GCS_1
         identifier: RestoreCacheFromGCS_1
         spec:
          connectorRef: account.gcp
          bucket: ci_cache
          key: gcs-{{ checksum filePath1 }} # example cache key based on file checksum
          archiveFormat: Tar
```
```
 stages:
  - stage:
    spec:
     sharedPaths:
      - /example/path # directory outside workspace to share between steps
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
 stages:
  - stage:
    name: Build
    identifier: Build
    type: CI
    spec:
     cloneCodebase: true
     execution:
      steps:
       - step:
         type: RestoreCacheGCS
         name: Restore Cache From GCS_1
         identifier: RestoreCacheFromGCS_1
         spec:
          connectorRef: account.gcp
          bucket: ci_cache
          key: gcp-{{ checksum "package.json" }}
          archiveFormat: Tar
...
       - step:
         type: SaveCacheGCS
         name: Save Cache to GCS_1
         identifier: SaveCachetoGCS_1
         spec:
          connectorRef: account.gcp
          bucket: ci_cache
          key: gcp-{{ checksum "package.json" }}
          sourcePaths:
           - /harness/node_modules
          archiveFormat: Tar
```
```bash
  stages:
    - stage:
       identifier: GCS_Save_Cache
       name: GCS Save Cache
       type: CI
       variables:
         - name: GCP_Access_Key
          type: String
          value: <+input>
         - name: GCP_Secret_Key
          type: Secret
          value: <+input>
       spec:
         sharedPaths:
           - /.config
           - /.gsutil
         execution:
           steps:
             - step:
                identifier: createBucket
                name: create bucket
                type: Run
                spec:
                  connectorRef: <+input>
                  image: google/cloud-sdk:alpine
                  command: |+
                    echo $GCP_SECRET_KEY > secret.json
                    cat secret.json
                    gcloud auth -q activate-service-account --key-file=secret.json
                    gsutil rm -r gs://harness-gcs-cache-tar || true

                    gsutil mb -p ci-play gs://harness-gcs-cache-tar

                  privileged: false
             - step:
                identifier: saveCacheTar
                name: Save Cache
                type: SaveCacheGCS
                spec:
                  connectorRef: <+input>
                  bucket: harness-gcs-cache-tar
                  key: cache-tar
                  sourcePaths:
                    - <+input>
                  archiveFormat: Tar
...
    - stage:
       identifier: gcs_restore_cache
       name: GCS Restore Cache
       type: CI
       variables:
         - name: GCP_Access_Key
          type: String
          value: <+input>
         - name: GCP_Secret_Key
          type: Secret
          value: <+input>
       spec:
         sharedPaths:
           - /.config
           - /.gsutil
         execution:
           steps:
             - step:
                identifier: restoreCacheTar
                name: Restore Cache
                type: RestoreCacheGCS
                spec:
                  connectorRef: <+input>
                  bucket: harness-gcs-cache-tar
                  key: cache-tar
                  archiveFormat: Tar
                  failIfKeyNotFound: true
```
```
       - step:
         ...
         when:
          stageStatus: Success ## Execute this step if the stage execution is successful thus far.
          condition: <+strategy.iteration> == 0 ## And execute this step if this JEXL condition evaluates to true
```
```
level=info name=drone-cache ts=2021-11-11T09:06:48.834761074Z caller=rebuilder.go:93 component=plugin component=rebuilder msg="cache built" took=253.210746ms
```
```
level=info name=drone-cache ts=2021-11-11T09:07:00.803158076Z caller=restorer.go:94 component=plugin component=restorer msg="cache restored" took=239.769663ms
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Modern continuous integration systems execute pipelines inside ephemeral environments that are provisioned solely for pipeline execution and are not reused from prior pipeline runs. As builds often require downloading and installing many library and software dependencies, caching these dependencies for quick retrieval at runtime can save a significant amount of time.

In addition to loading dependencies faster, you can also use caching to share data across stages in your Harness CI pipelines. You need to use caching to share data across stages because each stage in a Harness CI pipeline has its own build infrastructure.

Consider using [Cache Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md), a [Harness CI Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/harness-ci-intelligence.md) feature, to automatically cache and restore software dependencies with no extra configuration.

This topic explains how you can use the **Save Cache to GCS** and **Restore Cache from GCS** steps in your CI pipelines to save and retrieve cached data from Google Cloud Storage \(GCS\) buckets. Go to the Google Cloud documentation on [caching](https://cloud.google.com/storage/docs/caching) for details about caching in GCS. In your pipelines, you can also [save and restore cached data from S3](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md) or use Harness [Cache Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md).

You cannot share access credentials or other [Text Secrets](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) across stages.

This topic assumes you have created a pipeline and that you are familiar with the following:
- [CI key concepts](../../../../../continuous-integration/new-experience/new-to-harness-ci/key-concepts.md)
- [CI Build stage settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md)
- [Build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure.md)