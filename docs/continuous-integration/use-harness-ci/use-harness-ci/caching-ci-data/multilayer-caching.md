---
title: "multilayer-caching"
path: /continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/multilayer-caching.md
depth: 4
in_degree: 1
out_degree: 9
images_b64: 1
---
## Pattern for multilayer caching in CI pipelinesDirect link to heading(pattern-for-multilayer-caching-in-ci-pipelines)

The general pattern for multilayer caching in CI pipelines is as follows:
- Use multiple **Restore Cache** steps.
 - You need one step for each cache, as identified by a cache key, that you want to attempt to restore.
 - These steps represent a cadence of potential caches to restore. You want your pipeline to check if the first cache exists, and, if it does not, then check for the second cache, and so on.
- All **Restore Cache** steps except the last \(`n-1`\) must have **Fail if Key Does Not Exist** and a [failure strategy](../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md) that ignores the failure so that the step failure does not cause the entire pipeline to fail.
- All **Restore Cache** steps after the first \(`n+1`\) have a [conditional execution](../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md) so they only run if the preceding step failed.
- Use multiple **Save Cache** steps, which can run in parallel.
 - You need one step for each cache, as identified by a cache key, that you want to save.
 - The **Save Cache** steps do not need failure strategies or conditional execution conditions.

For a YAML example of the multilayer caching pattern, go to the .

## Configure multilayer cachingDirect link to heading(configure-multilayer-caching)

Follow these steps to configure multilayer caching in a [Build stage](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).

If you are using the visual editor in the Pipeline Studio, you can find **Conditional Execution** and **Failure Strategy** settings on the **Advanced** tab of your step settings.
1. Add **Restore Cache** steps. You need one step for each cache, as identified by a cache key, that you want to attempt to restore.
In this multilayer caching pattern, the cache keys represent a cadence of potential caches to restore, where you want your pipeline to check if the first cache exists, and, if it does not, then check for the second cache, and so on.
For example, the following YAML adds two **Restore Cache from GCS** steps to a pipeline:
For information about **Restore Cache** step settings, go to [Save and Restore Cache from S3](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md) and [Save and Restore Cache from GCS](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md).
2. On each **Restore Cache** step *except the last*, enable **Fail if Key Does Not Exist** and add a [failure strategy](../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md) where the step fails on **All Errors** and executes the **Ignore** action in response. For example:
This configuration causes the **Restore Cache** step to fail if the cache key does not exist, and the **Ignore** action allows the **Restore Cache** step to fail without causing the entire pipeline to fail.
Here is the YAML for two **Restore Cache from GCS** steps with the failure strategy applied to the first step:
3. On each **Restore Cache** step *except the first*, add a [conditional execution](../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md) that runs the step only if the preceding step failed.
Set the conditional execution to **Execute this step if the stage execution is successful thus far** \(`stageStatus: Success`\) and include the JEXL condition `<+execution.steps.L1_Caching.status> == "IGNORE_FAILED"`. For example:
Here is the YAML for two **Restore Cache from GCS** steps with the failure strategy applied to the first step and the conditional execution applied to the second step:
4. Add **Save Cache** steps. You need one step for each cache, as identified by a cache key, that you want to save. The **Save Cache** steps do not need failure strategies or conditional executions.
The following YAML example would add two **Save Cache to GCS** steps to a pipeline. This example uses `sharedPaths` to make the `/.m2/repository/` directory available to the **Save Cache** steps, because this directory is outside the default workspace directory \(`/harness`\). Go to for details.
For information about **Save Cache** step settings, go to [Save and Restore Cache from S3](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md) and [Save and Restore Cache from GCS](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md).
5. Optionally, you can run your **Save Cache** steps in parallel, which can reduce your build time. To do this, use the `- parallel` flag in the YAML editor or manually arrange the steps in the visual editor.
Here is the YAML for two **Save Cache to GCS** steps that run in parallel:
Here is how the parallel steps look in the visual editor:
![][img-1]
6. Add steps between your **Restore Cache** and **Save Cache** steps to complete your CI pipeline. These could include steps to build code, run tests, build and push images, upload artifacts, and so on.

## Pipeline YAML exampleDirect link to heading(pipeline-yaml-example)

Here is an example of a pipeline with multilayer caching. It has one stage with two **Restore Cache** steps and two **Save Cache** steps.

**SHAREDPATHS**

The `sharedPaths` setting is used to specify directories outside the default workspace directory \(`/harness`\).

In the above example, the `/.m2/repository/` directory is outside `/harness`, so it must be specified in `sharedPaths` for the steps to be able to access it.

Go to for details.

## TroubleshootingDirect link to heading(troubleshooting)

A Restore Cache step always fails even when the cache exists

Go to the [CI Knowledge Base](../../../../continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for caching-related questions and issues.

## Next stepsDirect link to heading(next-steps)
- Go to [Save and Restore Cache from S3](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md) to configure S3-based caching.
- Go to [Save and Restore Cache from GCS](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md) to configure GCS-based caching.

| [Previous Save and Restore Cache from Azure Blob Storage](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-azure.md) | [Next Confirm cache before installing dependencies](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/run-if-no-cache.md) |

Last updated 1 month ago

Was this helpful?
```
       - step:
         type: RestoreCacheGCS
         name: L1 Caching
         identifier: L1_Caching
         spec:
          connectorRef: YOUR_GCP_CONNECTOR
          bucket: YOUR_GCS_BUCKET_NAME
          key: harness-cache-{{ checksum "pom.xml" }}
          archiveFormat: Tar
       - step:
         type: RestoreCacheGCS
         name: L2 Cache
         identifier: L2_Cache
         spec:
          connectorRef: YOUR_GCP_CONNECTOR
          bucket: YOUR_GCS_BUCKET_NAME
          key: harness-cache-l2
          archiveFormat: Tar
```
```
       - step:
         type: RestoreCacheGCS
         ...
         spec:
          ...
          failIfKeyNotFound: true
         failureStrategies:
          - onFailure:
            errors:
             - AllErrors
            action:
             type: Ignore
```
```
       - step:
         type: RestoreCacheGCS
         name: L1 Caching
         identifier: L1_Caching
         spec:
          connectorRef: YOUR_GCP_CONNECTOR
          bucket: YOUR_GCS_BUCKET_NAME
          key: harness-cache-{{ checksum "pom.xml" }}
          archiveFormat: Tar
          failIfKeyNotFound: true
         failureStrategies:
          - onFailure:
            errors:
             - AllErrors
            action:
             type: Ignore
       - step:
         type: RestoreCacheGCS
         name: L2 Cache
         identifier: L2_Cache
         spec:
          connectorRef: YOUR_GCP_CONNECTOR
          bucket: YOUR_GCS_BUCKET_NAME
          key: harness-cache-l2
          archiveFormat: Tar
```
```
       - step:
         type: RestoreCacheGCS
         ...
         when:
          stageStatus: Success
          condition: <+execution.steps.L1_Caching.status> == "IGNORE_FAILED"
```
```
       - step:
         type: RestoreCacheGCS
         name: L1 Caching
         identifier: L1_Caching
         spec:
          connectorRef: YOUR_GCP_CONNECTOR
          bucket: YOUR_GCS_BUCKET_NAME
          key: harness-cache-{{ checksum "pom.xml" }}
          archiveFormat: Tar
          failIfKeyNotFound: true
         failureStrategies:
          - onFailure:
            errors:
             - AllErrors
            action:
             type: Ignore
       - step:
         type: RestoreCacheGCS
         name: L2 Cache
         identifier: L2_Cache
         spec:
          connectorRef: YOUR_GCP_CONNECTOR
          bucket: YOUR_GCS_BUCKET_NAME
          key: harness-cache-l2
          archiveFormat: Tar
         when:
          stageStatus: Success
          condition: <+execution.steps.L1_Caching.status> == "IGNORE_FAILED"
```
```
  - stage:
    name: build
    identifier: build
    type: CI
    spec:
     ...
     execution:
      steps:
      ...
      - step:
        type: SaveCacheGCS
        name: Save L2 Cache
        identifier: Save_L2_Cache
        spec:
         connectorRef: YOUR_GCP_CONNECTOR
         bucket: YOUR_GCS_BUCKET_NAME
         key: harness-cache-l2
         sourcePaths:
          - /.m2/repository/
         archiveFormat: Tar
      - step:
        type: SaveCacheGCS
        name: Save L1 Cache
        identifier: Save_L1_Cache
        spec:
         connectorRef: YOUR_GCP_CONNECTOR
         bucket: YOUR_GCS_BUCKET_NAME
         key: harness-cache-{{ checksum "pom.xml" }}
          sourcePaths:
           - /.m2/repository/
         archiveFormat: Tar
     sharedPaths:
      - /.m2/repository/
```
```
  - stage:
    name: build
    identifier: build
    type: CI
    spec:
     ...
     execution:
      steps:
      ...
       - parallel: ## This tells the pipeline to run the following steps in parallel.
         - step:
           type: SaveCacheGCS
           ...
         - step:
           type: SaveCacheGCS
           ...
     sharedPaths:
      - /.m2/repository/
```
```
pipeline:
 name: Cache Multilayer
 identifier: Cache_Multilayer
 projectIdentifier: default
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: build
    identifier: build
    type: CI
    spec:
     cloneCodebase: true
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
     execution:
      steps:
       - step:
         type: RestoreCacheGCS
         name: L1 Caching
         identifier: L1_Caching
         spec:
          connectorRef: YOUR_GCP_CONNECTOR
          bucket: YOUR_GCS_BUCKET_NAME
          key: harness-cache-{{ checksum "pom.xml" }}
          archiveFormat: Tar
          failIfKeyNotFound: true
         failureStrategies:
          - onFailure:
            errors:
             - AllErrors
            action:
             type: Ignore
       - step:
         type: RestoreCacheGCS
         name: L2 Cache
         identifier: L2_Cache
         spec:
          connectorRef: YOUR_GCP_CONNECTOR
          bucket: YOUR_GCS_BUCKET_NAME
          key: harness-cache-l2
          archiveFormat: Tar
         when:
          stageStatus: Success
          condition: <+execution.steps.L1_Caching.status> == "IGNORE_FAILED"
       - step: ## Between the Restore and Save Cache steps, add steps to build code, run tests, publish images, and so on.
         type: Run
         name: Run_1
         identifier: Run_1
         spec:
          shell: Sh
          command: |-
           mvn clean install
       - parallel: ## This tells the pipeline to run the following two Save Cache steps in parallel.
         - step:
           type: SaveCacheGCS
           name: Save L2 Cache
           identifier: Save_L2_Cache
           spec:
            connectorRef: YOUR_GCP_CONNECTOR
            bucket: YOUR_GCS_BUCKET_NAME
            key: harness-cache-l2
            sourcePaths:
             - /.m2/repository/
            archiveFormat: Tar
         - step:
           type: SaveCacheGCS
           name: Save L1 Cache
           identifier: Save_L1_Cache
           spec:
            connectorRef: YOUR_GCP_CONNECTOR
            bucket: YOUR_GCS_BUCKET_NAME
            key: harness-cache-{{ checksum "pom.xml" }}
            sourcePaths:
             - /.m2/repository/
            archiveFormat: Tar
     sharedPaths: ## This setting shares directories that are outside the default workspace directory (/harness).
      - /.m2/repository/
 properties:
  ci:
   codebase:
    connectorRef: YOUR_CODE_REPO_CONNECTOR_ID
    build: <+input>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Multilayer caching allows your pipeline to retrieve or check multiple caches. This is useful in cases where you have a series of caches that you want to attempt to restore, or you want to use an outdated cache in addition to loading some new components.

For example, it is a common practice in Ruby builds to add or change gems. In a pipeline with single-layer caching, adding a gem causes the cache key to fail to find a matching cache to restore. Without a restored cache, the build reinstalls all gems. In contrast, multilayer caching can reduce build time by pulling the most recent cache, which has all gems except the new one, and then installing only the new gem.

Multilayer caching is an advanced pattern that requires you to be familiar with:
- [CI pipeline creation](../../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md)
- **Save Cache** and **Restore Cache** steps:
 - [Save and Restore Cache from S3](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md)
 - [Save and Restore Cache from GCS](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md)
- [Failure strategies](../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)
- [Conditional execution settings](../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
