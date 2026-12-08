---
title: "save-restore-cache-in-harness"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/save-restore-cache-in-harness.md
depth: 5
in_degree: 2
out_degree: 3
images_b64: 0
---
## Save cache stepDirect link to heading(save-cache-step)

The `SaveCache` step allows you to select specific files or directories to cache to Harness-managed storage.

### YAML configurationDirect link to heading(yaml-configuration)

To configure the Save Cache step in Harness, use the `SaveCache` step type.

```
- step:
  type: SaveCache
  name: Save Cache to Harness
  identifier: Save_Cache_to_Harness
  spec:
   key: "harness-cache-{{ checksum 'pom.xml' }}"
   sourcePaths:
    - /root/.m2/repository
   archiveFormat: Tar
   override: true
```
### ExplanationDirect link to heading(explanation)

**Property**

**Type**

**Description**

`key`

Fixed Value, Runtime Input, Expression

**Required**. A unique key to identify the cache. It is highly recommended to use expressions \(like checksums\) to create dynamic keys based on your dependencies \(e.g., cache-\{\{ checksum "build.gradle" \}\} \).

`sourcePaths`

**Required**. A list of paths to the files or directories you want to cache.

`archiveFormat`

**Optional**. The archiving format to use. Supported values are Tar, Gzip, and Zstd. Default is Tar.

`override`

**Optional**. Boolean value. If set to true, it overrides an existing cache with the same key. Default is false.

## Restore cache stepDirect link to heading(restore-cache-step)

The `RestoreCache` step retrieves artifacts stored by a previous SaveCache step using the specified key.

### YAML configurationDirect link to heading(yaml-configuration-1)

## Output variablesDirect link to heading(output-variables)

The Restore Cache step produces output variables that indicate whether the cache was successfully restored. You can use these variables in subsequent steps to make decisions \(for example, skipping dependency installation if the cache was hit\).

**Output variable**

`cacheHit`

String

`true` if a cache matching the step's `key` was found and restored. `false` if no matching cache was found.

### Example usage of output variableDirect link to heading(example-usage-of-output-variable)

You can reference the output variable using the syntax `<+steps.stepIdentifier.output.outputVariables.cacheHit>`.

## Best practicesDirect link to heading(best-practices)

To maximize the efficiency of caching in your pipelines, consider the following best practices:

**Use Dynamic Keys based on Lock Files**: Avoid static cache keys. Instead, use checksums of dependency lock files \(such as pom.xml, package-lock.json, yarn.lock, or go.sum\). This ensures that the cache is automatically invalidated and refreshed only when your dependencies actually change.
- Good Key: `npm-cache-{{ checksum "package-lock.json" }}`
- Bad Key: npm-cache-v1

**Cache Dependencies, Not Build Artifacts**: These steps are designed for dependencies \(like ~/.m2/repository or node\_modules\) that rarely change between builds. Do not use caching for build artifacts that need to be passed reliably between stages; use standardized artifact management for that purpose.

**Include OS in Keys for Multi-Platform Pipelines**: If your pipeline runs on varying infrastructure \(e.g., sometimes Linux, sometimes macOS\), include the operating system in your cache key. Native dependencies often cannot be shared across different operating systems.

Example: `{{ matrix.os }}-maven-cache-{{ checksum "pom.xml" }}`

**Minimize Cache Scope**: Only cache the specific directories required. Caching overly large or root directories can lead to slow save/restore times that negate the speed benefits of caching.

| [Previous Docker layer caching](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/docker-layer-caching.md) | [Next Save and Restore Cache from S3](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md) |

Last updated 1 month ago

Was this helpful?
```
- step:
  type: RestoreCache
  name: Restore Cache from Harness
  identifier: Restore_Cache_from_Harness
  spec:
   key: "harness-cache-{{ checksum 'pom.xml' }}"
   archiveFormat: Tar
```
```bash
- step:
  type: Run
  name: Install Dependencies
  identifier: Install_Dependencies
  spec:
   shell: Sh
   # Only run install if cache was NOT restored
   command: |
    if [ "<+steps.Restore_Cache_from_Harness.output.outputVariables.cacheHit>" == "false" ]; then
     mvn clean install
    else
     echo "Cache restored, skipping install"
    fi
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness CI provides built-in steps to save and restore build cache, helping you reduce build times by reusing dependencies and artifacts across executions.

Previously, Harness-managed storage for caching was only available via [Cache Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md), for customers running on Harness Cloud.

Unlike Cache Intelligence, where Harness automatically restores cache at the start of a stage and saves it at the end, the new **Save Cache to Harness** and **Restore Cache from Harness** steps give you full flexibility. You can insert them anywhere in your stage, for example, after dynamically generating a cache key or before executing specific build commands.

Currently, the new **Save Cache to Harness** and **Restore Cache from Harness** steps are only available for stages running on **Harness Cloud** build infrastructure. This feature can be used alongside [Cache Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md)