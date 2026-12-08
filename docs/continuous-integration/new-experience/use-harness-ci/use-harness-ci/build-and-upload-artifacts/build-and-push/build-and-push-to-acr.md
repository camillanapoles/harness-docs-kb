---
title: "build-and-push-to-acr"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-acr.md
depth: 6
in_degree: 7
out_degree: 16
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to add the Build and Push to ACR step to a Harness CI pipeline
- How to configure Build and Push to ACR step settings
- How to handle root access requirements for Kubernetes build infrastructure

## Before you beginDirect link to heading(before-you-begin)
- **ACR access**: Access to ACR and an ACR repository where you can upload your image.
- **Azure Cloud Provider connector**: An .
- **Harness CI pipeline**: A [Harness CI pipeline](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md) that uses a Linux platform on a Kubernetes cluster build infrastructure.

### Kubernetes cluster build infrastructure is requiredDirect link to heading(kubernetes-cluster-build-infrastructure-is-required)

The **Build and Push to ACR** step is supported for Linux platforms on [Kubernetes cluster build infrastructures](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md) only. For other platforms and build infrastructures, use the [Build and Push to Docker Registry step](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md) to push to ACR.

### Root access is requiredDirect link to heading(root-access-is-required)

With Kubernetes cluster build infrastructures, all **Build and Push** steps use [Chainguard's maintained Kaniko fork](https://github.com/chainguard-forks/kaniko/blob/main/README.md). Kaniko can run as non-root in many cases. Root access is only required when your Dockerfile performs privileged operations \(e.g., installing system packages, modifying root-owned directories\).

If your build runs as non-root \(`runAsNonRoot: true`\), and you want to run the **Build and Push** step as root, you can set **Run as User** to `0` on the **Build and Push** step to use the root user for that individual step only.

If your security policy does not allow running as root, go to [Build and push with non-root users](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push-nonroot.md).

**KANIKO ROOT REQUIREMENTS**

With Kubernetes infrastructure, Build and Push steps use Kaniko which requires root user access. Set `runAsUser: 0` on the step only when your Dockerfile performs privileged operations like installing system packages or modifying system files. For enhanced security, keep your stage running as non-root and elevate only the Build and Push step when necessary.

### Add a Build and Push to ACR stepDirect link to heading(add-a-build-and-push-to-acr-step)

In your pipeline's **Build** stage, add a **Build and Push to ACR** step and configure the accordingly.

Here is a YAML example of a **Build and Push to ACR** step.

When you run a pipeline, you can observe the step logs on the [build details page](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md). If the **Build and Push to ACR** step succeeds, you can find the uploaded image on ACR.

You can also:
- [Build images without pushing](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md)
- [Build multi-architecture images](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-multi-arch.md)

### Build and Push to ACR step settingsDirect link to heading(build-and-push-to-acr-step-settings)

The **Build and Push to ACR** step has the following settings. Some settings are located under **Optional Configuration** in the visual pipeline editor.

**Name**

Enter a name summarizing the step's purpose. Harness automatically assigns an **Id** \([Entity Identifier](../../../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md)\) based on the **Name**. You can change the **Id**.

**Azure Connector**

The Harness Azure Cloud connector to use to connect to your ACR. This step supports Azure Cloud connectors that use access key authentication. This step does not support Azure Cloud connectors that inherit delegate credentials.

Go to [Add a Microsoft Azure Cloud Provider connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/add-a-microsoft-azure-connector.md) for details about Azure connectors, including required permissions.

**Repository**

The URL for the target ACR repository where you want to push your artifact. You must use this format: `CONTAINER-REGISTRY-NAME.azurecr.io/IMAGE-NAME`.

**Subscription Id**

Name or ID of an ACR subscription. This field is required for artifacts to appear in the build's **Artifacts** tab.

Go to the Microsoft documentation about [How to manage Azure subscriptions with the Azure CLI](https://learn.microsoft.com/en-us/cli/azure/manage-azure-subscriptions-azure-cli) for more details.

**Tags**

Add [Docker build tags](https://docs.docker.com/engine/reference/commandline/build/#tag). This is equivalent to the `-t` flag.

Add each tag separately.

When you push an image to a repo, you tag the image so you can identify it later. For example, in one pipeline stage, you push the image, and, in a later stage, you use the image name and tag to pull it and run integration tests on it.

Harness expressions are a useful way to define tags. For example, you can use the expression `<+pipeline.sequenceId>` as a tag. This expression represents the incremental build identifier, such as `9`. By using a variable expression, rather than a fixed value, you do not have to use the same image name every time.

For example, if you use `<+pipeline.sequenceId>` as a tag, after the pipeline runs, you can see the `Build Id` in the output.

And you can see where the `Build Id` is used to tag your image:

Later in the pipeline, you can use the same expression to pull the tagged image, such as `myrepo/myimage:<+pipeline.sequenceId>`.

**Base Image Connector**

Select an authenticated connector to download base images from a Docker-compliant registry. If you do not specify a Base Image Connector, the step downloads base images without authentication. Specifying a Base Image Connector is recommended because unauthenticated downloads generally have a lower rate limit than authenticated downloads.

When using base image connector, pushing to or pulling from multiple Docker registries with the same URL prefix \(e.g., https://index.docker.io\) is not supported. This limitation occurs because the second registry's credentials overwrite the first in the Docker config file. This issue does not affect registries with completely unique URLs, such as separate JFrog instances. This limitation does not apply to following build and push steps only on K8 - ACR, GAR, ECR.

**Optimize**

Select this option to enable `--snapshotMode=redo`. This setting causes file metadata to be considered when creating snapshots, and it can reduce the time it takes to create snapshots. Go to the Kaniko documentation for the [snapshotMode flag](https://github.com/chainguard-forks/kaniko?tab=readme-ov-file#flag---snapshot-mode) for more details.

For information about setting other kaniko runtime flags, go to .

**Dockerfile**

The name of the Dockerfile. If you do not provide a name, Harness assumes that the Dockerfile is in the root folder of the codebase.

**Context**

Enter a path to a directory containing files that make up the [build's context](https://docs.docker.com/engine/reference/commandline/build/#description). When the pipeline runs, the build process can refer to any files found in the context. For example, a Dockerfile can use a `COPY` instruction to reference a file in the context.

**Labels**

Specify [Docker object labels](https://docs.docker.com/config/labels-custom-metadata/) to add metadata to the Docker image.

**Build Arguments**

The [Docker build-time variables](https://docs.docker.com/engine/reference/commandline/build/#build-arg). This is equivalent to the `--build-arg` flag.

**Target**

The [Docker target build stage](https://docs.docker.com/engine/reference/commandline/build/#target), equivalent to the `--target` flag, such as `build-env`.

### Docker layer caching and remote cache imageDirect link to heading(docker-layer-caching-and-remote-cache-image)

There are two ways in which you can leverage Docker Layer Caching: **Enable Docker layer caching** \('caching' property\) or **Remote cache image** \('remoteCacheRepo' property\). Go to [Enable Docker layer caching for your build](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/docker-layer-caching.md) for more details.

### Environment Variables \(plugin runtime flags\)Direct link to heading(environment-variables-plugin-runtime-flags)

**Run as User**

Specify the user ID to use to run all processes in the pod if running in containers. Go to [Set the security context for a pod](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-the-security-context-for-a-pod) for more details.

Because the **Build and Push to ACR** step requires root access, use the **Run as User** setting if your build runs as non-root \(`runAsNonRoot: true`\) *and* you can run the **Build and Push to ACR** step as root. To do this, set **Run as User** to `0` on the **Build and Push to ACR** step to use the root user for this individual step only.

**Set Container Resources**

Set maximum resource limits for the resources used by the container at runtime:
- **Limit Memory:** The maximum memory that the container can use. You can express memory as a plain integer or as a fixed-point number using the suffixes `G` or `M`. You can also use the power-of-two equivalents `Gi` and `Mi`. The default is `500Mi`.
- **Limit CPU:** The maximum number of cores that the container can use. CPU limits are measured in CPU units. Fractional requests are allowed; for example, you can specify one hundred millicpu as `0.1` or `100m`. The default is `400m`. Go to [Resource units in Kubernetes](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#resource-units-in-kubernetes) for more details.

**Timeout**

Set the timeout limit for the step. Once the timeout limit is reached, the step fails and pipeline execution continues. To set skip conditions or failure handling for steps, go to:
- [Step Skip Condition settings](../../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md)
- [Step Failure Strategy settings](../../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md)

### Conditions, looping, and failure strategiesDirect link to heading(conditions-looping-and-failure-strategies)

You can find the following settings on the **Advanced** tab in the step settings pane:
- [Conditional Execution](../../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md): Set conditions to determine when/if the step should run.
- [Failure Strategy](../../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md): Control what happens to your pipeline when a step fails.
- [Use looping strategies](../../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md): Define a matrix, repeat, or parallelism strategy for an individual step.

## TroubleshootingDirect link to heading(troubleshooting)

What drives the Build and Push steps? What is kaniko?

Go to .

Does a kaniko build use images cached locally on the node? Can I enable caching for kaniko?

Go to .

Can I run Build and Push steps as root if my build infrastructure runs as non-root?

Go to .

Can I set kaniko and drone-docker runtime flags, such as skip-tls-verify or custom-dns?

Go to .

Can I push without building?

Go to .

Can I build without pushing?

Go to .

Is remote caching supported in Build and Push steps?

Go to .

Why does the Build and Push step not include the content of VOLUMES from my Dockerfile in the final image?

Go to .

Can I use a specific version of kaniko or drone-docker?

Go to .

How do I fix the kaniko container runtime error: kaniko should only be run inside of a container?

Go to [Kaniko container runtime error](../../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/kaniko-container-runtime-error.md).

Can I push and pull from two different docker registries that have the same prefix for registry URL?

Go to .

Why does the parallel execution of Build and Push steps fail when using Buildx on Kubernetes?

Go to .

Why do Build and Push steps fail with "Error while loading buildkit image: exit status 1" during DIND execution?

Go to .

## Next stepsDirect link to heading(next-steps)
- Go to [Build and push with non-root users](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push-nonroot.md) to configure builds that run without root access.
- Go to [Docker layer caching](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/docker-layer-caching.md) to speed up builds with layer caching.
- Go to [Build and Push to Docker Registry](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md) to push to other Docker-compliant registries.

| [Previous Build and Push to Docker](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md) | [Next Build and Push to ECR](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-ecr-step-settings.md) |

Last updated 5 days ago

Was this helpful?
```
- step:
  type: BuildAndPushACR
  name: BuildAndPushACR_1
  identifier: BuildAndPushACR_1
  spec:
   connectorRef: YOUR_AZURE_CONNECTOR_ID
   repository: CONTAINER-REGISTRY-NAME.azurecr.io/IMAGE-NAME
   caching: true
   tags:
    - <+pipeline.sequenceId>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic explains how to configure the **Build and Push to ACR** step in a Harness CI pipeline. This step is used to build and push to [Azure Container Registry \(ACR\)](https://azure.microsoft.com/en-us/products/container-registry).