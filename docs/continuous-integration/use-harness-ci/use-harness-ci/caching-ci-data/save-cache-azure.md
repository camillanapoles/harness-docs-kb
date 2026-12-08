---
title: "save-cache-azure"
path: /continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-azure.md
depth: 4
in_degree: 1
out_degree: 12
images_b64: 0
---
## Azure blob storage and connector requirementsDirect link to heading(azure-blob-storage-and-connector-requirements)

You need:
- A dedicated Azure Storage account for your Harness CI cache operations.
- A dedicated Azure Blob container for CI cache data.
Use a dedicated container for cache data only. Do not save files to the container manually. The Restore Cache operation fails if the container includes files that do not have a Harness cache key.
- An [Azure connector](../../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-a-microsoft-azure-connector.md) with read/write access to your target storage account and container.

## Add the save cache to Azure stepDirect link to heading(add-the-save-cache-to-azure-step)

Add the **Save Cache to Azure** step after steps that build and test your code.
1. Go to the pipeline and stage where you want to add the **Save Cache to Azure** step.
2. Select **Add Step**, select **Add Step** again, and then select **Save Cache to Azure** in the Step Library.
3. Configure the .
4. Select **Apply changes** to save the step.

To add a **Save Cache to Azure** step in the YAML editor, add a `type: SaveCacheAzure` step, then define the . The following are required:
- `connectorRef`: The Azure connector ID.
- `storageAccount`: The Azure Storage account name.
- `containerName`: The Azure Blob container name.
- `key`: The cache key to identify the cache.
- `sourcePaths`: Files and folders to cache. Specify each file or folder separately.
- `archiveFormat`: The archive format. The default format is `Tar`.

Here is a YAML example of a **Save Cache to Azure** step.

```
       - step:
         type: SaveCacheAzure
         name: Save Cache to Azure
         identifier: Save_Cache_to_Azure
         spec:
          connectorRef: account.azure_connector
          containerName: ci-cache
          storageAccount: yourstorageaccount
          key: cache-{{ checksum "pom.xml" }}
          sourcePaths:
           - /shared
          archiveFormat: Tar
...
```
### Save cache to Azure step settingsDirect link to heading(save-cache-to-azure-step-settings)

The **Save Cache to Azure** step has the following settings. Depending on the stage's build infrastructure, some settings might be unavailable or optional. Settings specific to containers, such as **Set Container Resources**, are not applicable when using the step in a stage with VM or Harness Cloud build infrastructure.

**Name**

Enter a name summarizing the step's purpose. Harness automatically assigns an **Id** \([Entity Identifier Reference](../../../../harness-platform/use-harness-platform/references/entity-identifier-reference.md)\) based on the **Name**. You can change the **Id**.

**Azure Connector**

The Harness Azure connector to use when saving the cache to Azure Blob Storage.

**Key**

The key to identify the cache.

You can use the checksum macro to create a key based on a file's checksum, for example: `myApp-{{ checksum filePath1 }}`

With this macro, Harness checks if the key exists and compares the checksum. If the checksum matches, Harness does not save the cache. If the checksum is different, Harness saves the cache.

The backslash character is not allowed as part of the checksum value here. This is a limitation of the Go language \(golang\) template. You must use a forward slash instead.
- Incorrect format: `cache-{{ checksum ".\src\common\myproj.csproj" }`
- Correct format: `cache-{{ checksum "./src/common/myproj.csproj" }}`

**Storage Account**

The Azure Storage account where you want to save the cache.

**Container Name**

The Azure Blob container where the cache is stored.

**Source Paths**

A list of the files/folders to cache. Add each file/folder separately.

**Archive Format**

Select the archive format. The default archive format is Tar.

**Override Cache**

Select this option if you want to override the cache when a cache with a matching **Key** already exists.

By default, the **Override Cache** option is set to false \(unselected\).

**Run as User**

Specify the user ID to use to run all processes in the pod if running in containers. Go to [Set the security context for a pod](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-the-security-context-for-a-pod) in the Kubernetes docs.

**Set Container Resources**

Maximum resources limits for the resources used by the container at runtime:
- **Limit Memory:** Maximum memory that the container can use. You can express memory as a plain integer or as a fixed-point number with the suffixes `G` or `M`. You can also use the power-of-two equivalents, `Gi` or `Mi`. Do not include spaces when entering a fixed value. The default is `500Mi`.
- **Limit CPU:** The maximum number of cores that the container can use. CPU limits are measured in CPU units. Fractional requests are allowed. For example, you can specify one hundred millicpu as `0.1` or `100m`. The default is `400m`. Go to [Resource units in Kubernetes](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#resource-units-in-kubernetes) in the Kubernetes docs.

**Timeout**

Set the timeout limit for the step. Once the timeout limit is reached, the step fails and pipeline execution continues. To set skip conditions or failure handling for steps, go to:
- [Step Skip Condition settings](../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Step Failure Strategy settings](../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)

By default, Harness cache steps do not preserve inode metadata, which means restored files can appear "new" on every build. This can cause cache growth over time, also called **cache snowballing**.

To address this, Harness supports a `preserveMetadata` flag, which can be configured as a stage variable `PLUGIN_PRESERVE_METADATA` set to `true`.

## How it worksDirect link to heading(how-it-works)

The `preserveMetadata` flag behaves as follows:
- `preserveMetadata: true`
Cache archives include inode metadata \(timestamps, ownership, permissions\).
Restored files keep their original metadata, enabling tools like Gradle pruning or `find -atime` to work correctly.
- `preserveMetadata: false` \(default\)
Metadata is not preserved. Restores are slightly faster, but tools that rely on timestamps treat all files as new.

## YAML examplesDirect link to heading(yaml-examples)

Here is an example of saving and restoring a Gradle cache with metadata preserved:

## Backward compatibilityDirect link to heading(backward-compatibility)

This change does not affect existing pipelines:
- The flag is optional and defaults to `false`.
- Pipelines without this setting continue to work as before.
- Old cache archives can still be restored even if `preserveMetadata` is enabled.

## BenefitsDirect link to heading(benefits)

Preserving inode metadata provides the following benefits:
- Prevents **cache snowballing** by keeping Gradle cache size stable across builds.
- Accurate pruning of unused dependencies in Gradle and similar tools.
- Supports other tools that rely on inode metadata \(for example, `find`, cleanup scripts\).

## TroubleshootingDirect link to heading(troubleshooting)

If your Gradle cache grows unexpectedly or pruning does not work:
- Enable `preserveMetadata: true` in both **Save Cache** and **Restore Cache** steps.
- Make sure the `key` values match across your Save/Restore steps.

## Add the restore cache from Azure stepDirect link to heading(add-the-restore-cache-from-azure-step)

Add the **Restore Cache from Azure** step before steps that build and test your code.
1. Go to the pipeline and stage where you want to add the **Restore Cache from Azure** step.
2. Select **Add Step**, select **Add Step** again, and then select **Restore Cache from Azure** in the Step Library.
3. Configure the . The storage account, container, and key must correspond with the settings in the **Save Cache to Azure** step.
4. Select **Apply changes** to save the step, and then select **Save** to save the pipeline.

To add a **Restore Cache from Azure** step in the YAML editor, add a `type: RestoreCacheAzure` step, and then define the . The following settings are required:
- `connectorRef`: The Azure connector ID.
- `storageAccount`: The Azure Storage account name. This must correspond with the Save Cache to Azure `storageAccount`.
- `containerName`: The Azure Blob container name. This must correspond with the Save Cache to Azure `containerName`.
- `key`: The cache key. This must correspond with the Save Cache to Azure `key`.
- `archiveFormat`: The archive format, corresponding with the Save Cache to Azure `archiveFormat`.

Here is a YAML example of a **Restore Cache from Azure** step.

### Restore cache from Azure step settingsDirect link to heading(restore-cache-from-azure-step-settings)

The **Restore Cache from Azure** step has the following settings. Depending on the stage's build infrastructure, some settings might be unavailable or optional. Settings specific to containers, such as **Set Container Resources**, are not applicable when using the step in a stage with VM or Harness Cloud build infrastructure.

The Harness connector to use when restoring the cache from Azure Blob Storage. If your pipeline also has a **Save Cache to Azure** step, these steps typically use the same connector.

The key identifying the cache that you want to retrieve. If your pipeline also has a **Save Cache to Azure** step, the key value must be the same to restore the previously-saved cache.

The Azure Storage account where the target cache is saved.

The Azure Blob container where the target cache is saved.

**Fail if Key Does Not Exist**

Select this option to fail the step if the specified **Key** does not exist.

By default, this option is set to false \(unselected\).

## Set shared paths for cache locations outside the stage workspaceDirect link to heading(set-shared-paths-for-cache-locations-outside-the-stage-workspace)

Steps in the same stage share the same , which is `/harness`. If your steps need to use data in locations outside the stage workspace, you must specify these as . This is required if you want to cache directories outside `/harness`. For example:

## Use the cache plugin stepDirect link to heading(use-the-cache-plugin-step)

You can also save and restore Azure caches using the [Cache Plugin](https://github.com/drone-plugins/drone-meltwater-cache) in a [Plugin step](../../../../continuous-integration/use-harness-ci/use-harness-ci/use-drone-plugins/plugin-step-settings-reference.md). Harness recommends the native **Save Cache to Azure** and **Restore Cache from Azure** steps described above.

Save and restore Azure cache with the Cache Plugin step

You must use separate Plugin steps to save and restore the cache.

**Restore cache with the Cache Plugin step**

**Save cache with the Cache Plugin step**

**Configure stage variables for the Cache Plugin step**

These stage variables help you avoid hardcoding values in Plugin step YAML:

Store sensitive values, such as tokens, as [Harness secrets](../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md). You can then use [Harness expressions](../../../../harness-platform/use-harness-platform/variables-and-expressions/harness-variables.md) to reference these secrets, such as `<+secrets.getValue("azure_key")>`.

## Troubleshoot cachingDirect link to heading(troubleshoot-caching)

Go to the [CI Knowledge Base](../../../../continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for questions and issues related to caching, data sharing, dependency management, workspaces, shared paths, and more. For example:
| [Previous Save and Restore Cache from GCS](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md) | [Next Multilayer caching](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/multilayer-caching.md) |

Last updated 1 month ago

Was this helpful?
```
steps:
 - step:
   type: SaveCache
   name: save-gradle-cache
   spec:
    key: gradle-cache
    paths:
     - ~/.gradle
    preserveMetadata: true
 - step:
   type: RestoreCache
   name: restore-gradle-cache
   spec:
    key: gradle-cache
    preserveMetadata: true
```
```
       - step:
         type: RestoreCacheAzure
         name: Restore Cache from Azure
         identifier: Restore_Cache_from_Azure
         spec:
          connectorRef: account.azure_connector
          containerName: ci-cache
          storageAccount: yourstorageaccount
          key: cache-{{ checksum "pom.xml" }}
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
         type: Plugin
         name: restore cache from Azure
         identifier: restore_cache_from_Azure
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: plugins/cache
          settings:
           restore: true
           cache_key: <+pipeline.variables.AZURE_CONTAINER>/<+pipeline.identifier>/{{ .Commit.Branch }}-{{ checksum "<+pipeline.variables.BUILD_PATH>/build.gradle" }}
           archive_format: gzip
           mount:
            - <+pipeline.variables.GRADLE_HOME>/caches/
           region: <+pipeline.variables.REGION>
           account_key: <+pipeline.variables.AZURE_KEY>
           account_name: <+pipeline.variables.AZURE_BLOB_ACCOUNT>
           backend: azure
```
```
       - step:
         type: Plugin
         name: save cache to Azure
         identifier: save_cache_to_Azure
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
          image: plugins/cache
          settings:
           rebuild: true
           cache_key: <+pipeline.variables.AZURE_CONTAINER>/<+pipeline.identifier>/{{ .Commit.Branch }}-{{ checksum "<+pipeline.variables.BUILD_PATH>/build.gradle" }}
           archive_format: gzip
           mount:
            - <+pipeline.variables.GRADLE_HOME>/caches/
           region: <+pipeline.variables.REGION>
           account_key: <+pipeline.variables.AZURE_KEY>
           account_name: <+pipeline.variables.AZURE_BLOB_ACCOUNT>
           backend: azure
```
```
 variables:
  - name: AZURE_CONTAINER
   type: String
   value: somecontainer
  - name: AZURE_BLOB_ACCOUNT
   type: String
   value: someaccount
  - name: REGION
   type: String
   value: westus2
  - name: AZURE_KEY
   type: String
   value: <+secrets.getValue("azureblobkey")>
  - name: GRADLE_HOME
   type: String
   value: /harness/gradle
  - name: BUILD_PATH
   type: String
   value: gradle-examples/some-gradle-examples
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can use caching to share data across stages or run pipelines faster by reusing data from previous builds.

Consider using [Cache Intelligence](../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md), a [Harness CI Intelligence](../../../../continuous-integration/use-harness-ci/use-harness-ci/harness-ci-intelligence.md) feature, to automatically cache and restore software dependencies.

You can cache data to an Azure Blob Storage container in one stage using the **Save Cache to Azure** step, and restore it in the same stage or a following stage using the **Restore Cache from Azure** step. You cannot share access credentials or other [Text Secrets](../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) across stages.

This topic explains how to configure the **Save Cache to Azure** and **Restore Cache from Azure** steps in Harness CI.