---
title: "cache-intelligence"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md
depth: 5
in_degree: 19
out_degree: 12
images_b64: 0
---
## Supported tools and pathsDirect link to heading(supported-tools-and-paths)

Cache Intelligence fully supports **Bazel**, **Maven**, **Gradle**, **Yarn**, **Go**, **Node**, **VB** \(with .Net\), **F\#** \(with .Net\) and **MSBuild/dotnet** \(only for C\#\) build tools, as long as default cache paths are used.

Below is a list of the default locations cached using Cache Intelligence:

**Build Tool**

**Dependency Management file**

**Default Path cached**

`Maven`

pom.xml

.m2/repository

`Gradle`

build.gradle

`Bazel`

WORKSPACE

`Node`

yarn.lock

.yarn

`Go`

go.mod

`C# .Net`

\*.csproj

.nuget/packages

`VB .Net`

\*.vbproj

`F# .Net`

\*.fsproj

By default, Cache Intelligence searches for the exact filenames listed in the table above under the **Dependency Management file**.

Harness Cache Intelligence will explore the root directory as well as one directory depth below for the file to determine the tool that a customer is using in the repository.

This then determines the **Default Path Cached** location that Harness will save and restore as a part of the Cache Intelligence process.

To make modifications for other build tools or non-default cache locations, use Cache Intelligence with .

## Cache storageDirect link to heading(cache-storage)

When you use Cache Intelligence with Harness CI Cloud, the cache is stored in the Harness-managed environment. When running builds on self-managed infrastructure, you will need to provide your own storage.

When you use Cache Intelligence with [Harness CI Cloud](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md), you do not need to bring your own storage, because the cache is stored in Harness-managed Harness Cloud storage.

All pipelines in the account use the same cache storage, and each build tool has a unique cache key that is used to restore the appropriate cache data at runtime.

The cache storage limit depends on your subscription plan type. Go to to review usage limits.

Harness does not limit the number of caches you can store, but, once you reach your storage limit, Harness continues to save new caches by automatically evicting old caches.

The cache retention window is 15 days, which resets whenever a cache is updated.

For blobs larger than 5 GB, multi-part upload \(enabled via FF `CI_ENABLE_MULTIPART`\) is used for caching to storage, while standard uploads are used for blobs up to 5 GB.

When running builds in self-managed infrastructures, that Harness can use to seamlessly store and manage the cache.

Set a bucket-level retention policy for efficient cache management.

You can also override the storage connector and configure sidecar container settings at the stage level. Go to to configure per-stage overrides.

## Enable Cache IntelligenceDirect link to heading(enable-cache-intelligence)

Follow these steps to enable Cache Intelligence:
1. If you are *not* using Harness Cloud build infrastructure, you must that Harness can use to store and manage caches.
This is not required for Harness Cloud build infrastructure. Go to for more details.
2. Enable Cache Intelligence in each applicable stage in your pipeline.
To do this in the Visual editor, select a **Build** stage, select the stage's **Overview** tab, and then select **Enable Cache Intelligence**.
To do this in the YAML editor, add the following to your pipeline's `stage.spec`:
3. Add if you are using an unsupported build tool, a non-default cache location, or a Windows platform. For a list of supported tools, go to .
4. You can also:
## Customize cache pathsDirect link to heading(customize-cache-paths)

Cache Intelligence stores the data to be cached in the `/harness` directory by default. You can use `paths` to specify a list of locations to be cached. This is useful if:
- You are *not* using a .
- You have customized cache locations, such as with `yarn config set cache-folder`.
- You are using a Windows platform.

When using custom paths, you must also provide a cache key. **If a cache path is specified without a key, Cache Intelligence will be disabled**, skipping cache operations.
1. In the same stage where you enabled Cache Intelligence, go to the **Overview** tab, and make sure **Enable Cache Intelligence** is selected.
2. In **Paths**, specify cache paths.
On Windows platforms, you might need to specify the cache path from `C:`, such as `C:\harness\node_modules`.
3. Cache paths outside the `/harness` directory must *also* be declared in .

In the same stage where you enabled Cache Intelligence, add a list of `paths` to cache under `stage.spec.caching`. For example:

On Windows platforms, you might need to specify the cache path from `C:`, such as `C:\harness\node_modules`.

Cache paths outside the `/harness` directory must *also* be declared in . Add the list of `sharedPaths` under `stage.spec`, for example:

## Customize cache keysDirect link to heading(customize-cache-keys)

Harness generates a cache key from a hash of the build lock file \(such as `pom.xml`, `build.gradle`, or `package.json`\) that Harness detects. If Harness detects multiple tools or multiple lock files, Harness combines the hashes to create the cache key.

You can define custom cache keys if you do not want to use the default cache key naming behavior or you have a use case that requires defining custom cache keys, such as .

When **Cache Intelligence** is enabled, the cache plugin automatically detects build tools and determines cache paths, unless custom paths are specified. Cache paths are stored under `<account_id>/default/path/to/directory`.
1. In the same stage where you enabled Cache Intelligence, go to the **Overview** tab, and make sure **Enable Cache Intelligence** is selected.
2. Enter the custom key value in **Key**.

To customize the cache key in the YAML editor, add `key: CUSTOM_KEY_VALUE` under `stage.spec.caching` in the same stage where you enabled Cache Intelligence.

You can use [fixed values, runtime inputs, and expressions](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/runtime-inputs.md) for the key value.

### Cache Intelligence in parallel stagesDirect link to heading(cache-intelligence-in-parallel-stages)

If you have multiple stages that run in parallel, you must use for each stage that uses Cache Intelligence. This prevents conflicts when the parallel stages attempt to save or retrieve caches concurrently.

If your stage uses a matrix or repeat [looping strategy](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) that generates multiple stage instances, you can construct a key using a [Harness expression](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/harness-variables.md) to generate unique cache keys, such as `prefix-{{ checksum "<filename>" }}-<+matrix.axesName>`. The `<+matrix.axesName>` expression references the axes name ensuring a unique key for the cell. Follow the snippet below for an example:

This produces a unique cache key for the matrix like so:

`key=cache-f6811cecc83b9b3889c41e720d5ee4a5-17/.gradle`

`key=cache-f6811cecc83b9b3889c41e720d5ee4a5-21/.gradle`

## Define cache policyDirect link to heading(define-cache-policy)

The cache policy defines how you use caching in a stage.

For example, if your pipeline has two stages, you might want to restore the cache in the first stage and then save the cache in the second stage, rather than both saving and restoring the cache in both stages.

To configure the cache policy, add `policy: pull | push | pull-push` to `stage.spec.caching`.
- `policy: pull` - Only restore cache.
- `policy: push` - Only save cache.
- `policy: pull-push` - Save and restore cache. This is the default setting.

For example, here is a pipeline with two Build \(`CI`\) stages using Cache Intelligence. The first stage's cache policy is set to `pull` only, and the second stage's cache policy is set to `push` only. When this pipeline runs, the first stage restores the build cache, and the second stage saves the cache at the end of the build.

## Enable cache overrideDirect link to heading(enable-cache-override)

The cache override allows you to force push the cache even if the cache key has not changed.

By default, cache override is set to `true` regardless of cache changes. This is useful if you have infrequent builds and want to ensure your cache remains fresh. You can change the default behaviour in .

To configure the cache override, add `override: true | false` to `stage.spec.caching`.
- `override: true` - Always save the cache. Currently, this is the default setting.
- `override: false` - Only save the cache if there are changes.

For example:
* * *

## Override storage and sidecar settingsDirect link to heading(override-storage-and-sidecar-settings)

When running Cache Intelligence on self-managed Kubernetes infrastructure, the cache sidecar uses storage connector and container settings from your account-level Default Settings by default. You can override any of these individually per stage under `stage.spec.caching` to use different connectors or resource allocations for specific stages.

**FALLBACK BEHAVIOR**

Each field falls back independently. You only need to specify the fields you want to override. For example, if you specify `connectorRef` but omit `region`, the stage uses the stage-level connector with the account-level region. Any field not specified at the stage level uses the value from .

These settings apply only to Kubernetes build infrastructure.

### Override the storage connector and bucketDirect link to heading(override-the-storage-connector-and-bucket)

Use `connectorRef`, `region`, and `bucket_name` to override the storage settings configured in your account-level Default Settings.
- `connectorRef` specifies the connector ID for cloud storage. This overrides the Cloud Storage Connector from Default Settings. Supported connector types include AWS S3, GCP Cloud Storage, Azure Blob Storage, and S3-compatible storage.
- `region` specifies the bucket region. This overrides the account-level Region setting.
- `bucket_name` specifies the bucket name. This overrides the account-level Bucket Name setting.

### Configure run-as-userDirect link to heading(configure-run-as-user)

Use `runAsUser` to set the user ID \(UID\) for the cache sidecar container. This corresponds to the Kubernetes `securityContext.runAsUser` property.

This is useful when your cluster enforces non-root security policies or when you need root access \(UID 0\) for the sidecar container.

### Configure sidecar container resourcesDirect link to heading(configure-sidecar-container-resources)

Use `resources` to define Kubernetes resource requests and limits for the cache sidecar container. This controls memory and CPU allocation to prevent the sidecar from being OOMKilled or starving other containers in the pod.

### Full YAML referenceDirect link to heading(full-yaml-reference)

The following example shows all available `caching` properties:
* * *

## Cache Intelligence APIDirect link to heading(cache-intelligence-api)

You can use the Cache Intelligence API to get information about the cache or delete the cache.

API key authentication is required. You need a [Harness API key](../../../../../harness-platform/new-experience/harness-platform-resources/automation/api/add-and-manage-api-keys.md) with [core\_account\_edit](../../../../../harness-platform/new-experience/harness-platform-resources/automation/api/api-permissions-reference.md) permission. Go to [Manage API keys](../../../../../harness-platform/new-experience/harness-platform-resources/automation/api/add-and-manage-api-keys.md) for details about API keys. Go to the [Harness API documentation](https://apidocs.harness.io/#section/Introduction/Authentication) for details about authentication.

### Get cache metadataDirect link to heading(get-cache-metadata)

Get metadata about the cache, such as the size and path.

### Delete cacheDirect link to heading(delete-cache)

Delete the entire cache, or use the optional `path` parameter to delete a specific subdirectory in the cache.

## Troubleshoot cachingDirect link to heading(troubleshoot-caching)

### Ignoring Cache Intel Directories in Apache RAT ScansDirect link to heading(ignoring-cache-intel-directories-in-apache-rat-scans)

If you are using the Apache RAT plugin for license compliance, it may incorrectly mark Harness Cache Intelligence directories as invalid files. This can cause unnecessary failures in your build pipeline.

To avoid this, explicitly exclude the following directories in your `pom.xml` file or plugin configuration.

**Directories to Ignore**
- Build Intelligence: `/harness/.mvn`
- Cache Intelligence: `/harness/.m2`, `/harness/.mvn`

Add the following snippet under the `<build>` section to configure the apache-rat-plugin to ignore these paths:

**Example: Apache RAT plugin in**`pom.xml`

Go to your specific plugin's documentation for the correct exclusion syntax. This issue applies to any license-compliance plugin \(e.g., [Apache RAT](https://creadur.apache.org/rat/), [License Maven Plugin](https://www.mojohaus.org/license-maven-plugin/), or similar source-auditing tools\).

### License-checking plugins flagging files in the cache directoryDirect link to heading(license-checking-plugins-flagging-files-in-the-cache-directory)

License-compliance plugins may also flag files stored under the default `/harness` cache directory, including Maven dependencies and other cached artifacts that lack expected license headers.

**Workarounds:**
- **Redirect Maven local repository**: Set `-Dmaven.repo.local=/tmp/.m2/repository` in your Maven command to store dependencies outside the `/harness` directory, so the plugin does not scan them. For example:
- **Configure custom cache paths**: Use the option to store cached data in a directory excluded from license scans.
- **Exclude the cache directory in your plugin configuration**: Add the `/harness` directory to your plugin's exclusion list. For example, in a `.rat-excludes` file:
Go to your specific plugin's documentation for the correct exclusion syntax.

### Gradle cache locationDirect link to heading(gradle-cache-location)

Harness sets the following environment variable for Gradle builds:

As a result:
- All Gradle dependencies and caches are saved and restored from `/harness/.gradle` because `/harness` is a shared directory that can be accessed across all steps.
- Cache Intelligence and the Save/Restore Cache steps are optimized for this path.
- This location is different from the default Gradle cache location \(`~/.gradle`\).

Cache Intelligence is not currently supported on local \(self-managed\) infrastructure.

Go to the [CI Knowledge Base](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for questions and issues related to caching, data sharing, dependency management, workspaces, shared paths, and more. For example:
| [Previous Share CI data across steps and stages](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/share-ci-data-across-steps-and-stages.md) | [Next Docker layer caching](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/docker-layer-caching.md) |

Last updated 5 days ago

Was this helpful?
```
caching:
 enabled: true
```
```
- stage:
  name: Build
  identifier: Build
  type: CI
  spec:
   caching:
    enabled: true
    paths:
     - /harness/node_modules
   cloneCodebase: true
```
```
- stage:
  name: Build
  identifier: Build
  type: CI
  spec:
   caching:
    enabled: true
    paths: # All custom cache paths.
     - /harness/node_modules # Custom cache path within /harness directory.
     - /my_cache_directory/module_cache1 # Custom cache path outside /harness directory.
   cloneCodebase: true
   platform:
    os: Linux
    arch: Amd64
   runtime:
    type: Cloud
    spec: {}
   sharedPaths: # All shared paths outside /harness directory. These can be cache paths or other shared paths for your pipeline.
    - /my_cache_directory/module_cache1 # Custom cache path outside /harness directory.
```
```
- stage:
  name: Build
  identifier: Build
  type: CI
  spec:
   caching:
    enabled: true
    key: <+input> # This example uses runtime input so that the user specifies the cache key at runtime.
   cloneCodebase: true
```
```
- stage:
  name: Build
  identifier: Build
  type: CI
  spec:
   cloneCodebase: true
   caching:
    enabled: true
    override: true
    key: cache-{{ checksum "build.gradle" }}-<+matrix.javaVersion>
```
```
 stages:
  - stage:
    name: buildStage1
    identifier: buildstage1
    description: ""
    type: CI
    spec:
     cloneCodebase: true
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
     caching:
      enabled: true
      policy: pull # Define cache policy.
     execution:
      steps:
       ...
  - stage:
    name: buildStage2
    identifier: buildstage2
    description: ""
    type: CI
    spec:
     cloneCodebase: true
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
     caching:
      enabled: true
      policy: push # Define cache policy.
     execution:
      steps:
       ...
```
```
- stage:
  name: Build
  identifier: Build
  type: CI
  spec:
   caching:
    enabled: true
    override: false # Define cache override.
   cloneCodebase: true
```
```
- stage:
  name: Build
  identifier: Build
  type: CI
  spec:
   caching:
    enabled: true
    connectorRef: azure_connector
    region: eastus
    bucket_name: my-cache-bucket
   cloneCodebase: true
```
```
- stage:
  name: Build
  identifier: Build
  type: CI
  spec:
   caching:
    enabled: true
    runAsUser: 0
   cloneCodebase: true
```
```
- stage:
  name: Build
  identifier: Build
  type: CI
  spec:
   caching:
    enabled: true
    resources:
     requests:
      memory: 512Mi
      cpu: 400m
     limits:
      memory: 2Gi
      cpu: 1000m
   cloneCodebase: true
```
```
- stage:
  name: Build
  identifier: Build
  type: CI
  spec:
   caching:
    enabled: true
    override: true
    paths:
     - /harness/node_modules
    key: cache-{{ checksum "package-lock.json" }}
    policy: pull-push
    connectorRef: my_connector
    region: us-west-2
    bucket_name: my-cache-bucket
    runAsUser: 0
    resources:
     requests:
      memory: 512Mi
      cpu: 400m
     limits:
      memory: 2Gi
      cpu: 1000m
   cloneCodebase: true
```
```bash
curl --location --request GET 'https://app.harness.io/gateway/ci/cache/info?accountIdentifier=$YOUR_HARNESS_ACCOUNT_ID' \
--header 'Accept: application/json' \
--header 'X-API-KEY: $API_KEY'
```
```bash
curl --location --request DELETE 'https://app.harness.io/gateway/ci/cache?accountIdentifier=$YOUR_HARNESS_ACCOUNT_ID&path=/path/to/deleted/directory' \
--header 'Accept: application/json' \
--header 'X-API-KEY: $API_KEY'
```
```html
<build>
 <plugins>
  <plugin>
   <groupId>org.apache.rat</groupId>
   <artifactId>apache-rat-plugin</artifactId>
   <version>0.15</version>
   <configuration>
    <excludes>
     <exclude>/harness/.mvn</exclude>
     <exclude>/harness/.m2</exclude>
    </excludes>
   </configuration>
   <executions>
    <execution>
     <phase>verify</phase>
     <goals>
      <goal>check</goal>
     </goals>
    </execution>
   </executions>
  </plugin>
 </plugins>
</build>
```
```bash
mvn build -Dmaven.repo.local=/tmp/.m2/repository
```
```
/harness/**
```
```
GRADLE_USER_HOME=/harness/.gradle
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Modern continuous integration systems execute pipelines inside ephemeral environments that are provisioned solely for pipeline execution and are not reused from prior pipeline runs. As builds often require downloading and installing many library and software dependencies, caching these dependencies for quick retrieval at runtime can save a significant amount of time.

With **Cache Intelligence**, a [Harness CI Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/harness-ci-intelligence.md) feature, Harness automatically caches and restores software dependencies to speed up your builds with no extra configuration.

Cache Intelligence is supported on Harness Cloud and Kubernetes [build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/which-build-infrastructure-is-right-for-me.md). It is not supported on local \(self-managed\) build infrastructure.
- Cache Intelligence is GA.
- Supported on Cloud and Kubernetes build infrastructure.
- Cache Intelligence is enabled by default for newly created CI stages \(configurable in [CI Build stage settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md)\).

**S3 options via stage variables \(applies to both Cache Intelligence*****and*****S3 cache steps\):**
- **Path Style**: Set `PLUGIN_PATH_STYLE: "true"` as a **stage variable**. This is injected into all steps and used by Cache Intelligence and S3 cache steps.
- **Encryption**: To enable server-side encryption for cache artifacts uploaded to S3, set the **encryption stage variables** described in . These variables are **stage-scoped** and affect **both** Cache Intelligence and S3 cache steps.