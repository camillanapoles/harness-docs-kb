---
title: "share-ci-data-across-steps-and-stages"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/share-ci-data-across-steps-and-stages.md
depth: 5
in_degree: 5
out_degree: 12
images_b64: 0
---
## Share data between steps in a stageDirect link to heading(share-data-between-steps-in-a-stage)

When a pipeline runs, it creates a temporary volume for each stage called a *workspace*. During initialization, the stage clones your codebase to the root of the workspace. Then, the steps in the stage run inside the root. The workspace is a volume that persists for the lifetime of the stage and enables steps in that stage to communicate and share state information. The workspace is destroyed when the stage ends.

The workspace is the current working directory for each step in the stage, and the default shared working directory for any stage is `/harness`. Any step in the stage can create, retrieve, update, and delete files in this folder. If you need to share additional volumes between steps in the stage, you can add **Shared Paths** in the [Build stage settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md). Paths must begin with a forward slash, such as `/vol`.

For example, the maven `m2` repo is stored in `/root/.m2` by default, which is outside the `/harness` directory. If your Build stage uses Maven, you can specify `/root/.m2` as a **Shared Path** so that all steps in that stage can access that directory.

## Share data across stagesDirect link to heading(share-data-across-stages)

How you share data across stages depends on the type of data you need to share. You can:
- in one stage and pull them into another stage with, for example, a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md).
- in one stage and pull that image in another stage. For example, you could build and push a Docker image, then pull and run it in a [Background step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) and then use a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) to run integration tests on the image.

## Use caching to reduce build timeDirect link to heading(use-caching-to-reduce-build-time)

Use the following caching methods to reduce build time:
- [Docker layer caching](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/docker-layer-caching.md)
- [Harness Cache Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md)
- [Save and Restore Caches from S3 buckets](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/saving-cache.md)
- [Save and Restore Caches from GCS buckets](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs.md)
- [Save and Restore Caches from Azure storage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-azure.md)

You cannot share access credentials or other [Text Secrets](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) with caching.

**MULTILAYER CACHING**

For multilayer caching, use multiple **Restore Cache** and **Save Cache** steps according to the pattern described in [Multilayer caching](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/multilayer-caching.md).

## Run dependent servicesDirect link to heading(run-dependent-services)

If you need to maintain a long-running service for the duration of a stage, use a [Background step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md).

## Troubleshoot caching and data sharingDirect link to heading(troubleshoot-caching-and-data-sharing)

Go to the [CI Knowledge Base](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for questions and issues related to caching, data sharing, dependency management, workspaces, shared paths, and more. For example:
| [Previous Share & Cache CI Data](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data.md) | [Next Cache Intelligence](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic describes how you can cache and share data across steps, stages, and builds.