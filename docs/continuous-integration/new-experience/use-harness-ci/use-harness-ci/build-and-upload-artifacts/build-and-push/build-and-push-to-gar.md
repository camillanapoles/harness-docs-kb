---
title: "build-and-push-to-gar"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-gar.md
depth: 6
in_degree: 8
out_degree: 14
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to configure the Build and Push to GAR step in a Harness CI pipeline
- How to manage root access requirements for Kubernetes cluster build infrastructures
- How to review and set the Build and Push to GAR step settings

## Before you beginDirect link to heading(before-you-begin)
- **GAR access**: You need access to Google Artifact Registry \(GAR\) and a GAR repository.
- **Harness CI pipeline**: You need a [Harness CI pipeline](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).
- **GCP connector**: You need a configured in Harness.

This topic explains how to configure the **Build and Push to GAR** step in a Harness CI pipeline. This step is used to build and push to [Google Artifact Registry \(GAR\)](https://cloud.google.com/artifact-registry).

OIDC-based authentication is supported in the **Build and Push to GAR** step only when using BuildX. When using Kaniko for building a Docker image, OIDC is not supported.

### Kubernetes cluster build infrastructures require root accessDirect link to heading(kubernetes-cluster-build-infrastructures-require-root-access)

With Kubernetes cluster build infrastructures, **Build and Push** steps use [Chainguard's maintained Kaniko fork](https://github.com/chainguard-forks/kaniko/blob/main/README.md). Other build infrastructures use [drone-docker](https://github.com/drone-plugins/drone-docker/blob/master/README.md). Kaniko can run as non-root in many cases. Root access is only required when your Dockerfile performs privileged operations \(e.g., installing system packages, modifying root-owned directories\).

If your build runs as non-root \(`runAsNonRoot: true`\), and you want to run the **Build and Push** step as root, you can set **Run as User** to `0` on the **Build and Push** step to use the root user for that individual step only.

If your security policy does not allow running as root, go to [Build and push with non-root users](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push-nonroot.md).

**KANIKO ROOT REQUIREMENTS**

With Kubernetes infrastructure, Build and Push steps use Kaniko which requires root user access. Set `runAsUser: 0` on the step only when your Dockerfile performs privileged operations like installing system packages or modifying system files. For enhanced security, keep your stage running as non-root and elevate only the Build and Push step when necessary.

### Add a Build and Push to GAR stepDirect link to heading(add-a-build-and-push-to-gar-step)

In your pipeline's **Build** stage, add a **Build and Push to GAR** step and configure the accordingly.

Here is a YAML example of a **Build and Push to GAR** step.

When you run a pipeline, you can observe the step logs on the [build details page](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md). If the **Build and Push to GAR** step succeeds, you can find the uploaded image on GAR.

You can also:
- [Build images without pushing](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md)
- [Build multi-architecture images](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-multi-arch.md)

### Build and Push to GAR step settingsDirect link to heading(build-and-push-to-gar-step-settings)

The **Build and Push to GAR** step has the following settings. Depending on the stage's build infrastructure, some settings might be unavailable or optional. Settings specific to containers, such as **Set Container Resources**, are not applicable when using a VM or Harness Cloud build infrastructure.

**Name**

Enter a name summarizing the step's purpose. Harness automatically assigns an **Id** \([Entity Identifier](../../../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md)\) based on the **Name**. You can change the **Id**.

**GCP Connector**

The Harness GCP connector to use to connect to GAR. The GCP account associated with the GCP connector needs specific roles. Go to the [Google Cloud Platform \(GCP\) connector settings reference](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/gcs-connector-settings-reference.md) for more details.

This step supports GCP connectors that use access key authentication. It does not support GCP connectors that inherit delegate credentials.

If you are using this step with Harness Cloud build infrastructure, you can also leverage the [OIDC connectivity mode](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/gcs-connector-settings-reference.md) in your GCP connector.

**Host**

The Google Artifact Registry hostname, for example `LOCATION-docker.pkg.dev`. Go to the GAR documentation on [Repository and image names](https://cloud.google.com/artifact-registry/docs/docker/names) for more details.

**Project ID**

The [Google Cloud Console Project ID](https://cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects). Go to the GAR documentation on [Repository and image names](https://cloud.google.com/artifact-registry/docs/docker/names) for more details.

**Image Name**

The name of the repository where you want to push the artifact and the name you want to give the image, such as `REPO_NAME/IMAGE_NAME`. Go to the GAR documentation on [Repository and image names](https://cloud.google.com/artifact-registry/docs/docker/names) for more details.

The target repository must be a [standard repository](https://cloud.google.com/artifact-registry/docs/repositories#mode).

**Tags**

Add [Docker build tags](https://docs.docker.com/engine/reference/commandline/build/#tag). This is equivalent to the `-t` flag. Go to the GAR documentation on [Tagging images](https://cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling#tag) for more details.

Add each tag separately.

When you push an image to a repo, you tag the image so you can identify it later. For example, in one pipeline stage, you push the image, and, in a later stage, you use the image name and tag to pull it and run integration tests on it.

Harness expressions are a useful way to define tags. For example, you can use the expression `<+pipeline.sequenceId>` as a tag. This expression represents the incremental build identifier, such as `9`. By using a variable expression, rather than a fixed value, you do not have to use the same image name every time.

For example, if you use `<+pipeline.sequenceId>` as a tag, after the pipeline runs, you can see the `Build Id` in the output.

And this same number is applied as the tag for your image in GAR.

Later in the pipeline, you can use the same expression to pull the tagged image, such as `REPO_NAME/IMAGE_NAME:<+pipeline.sequenceId>`.

**Base Image Connector**

Select an authenticated connector to download base images from a Docker-compliant registry. If you do not specify a **Base Image Connector**, the step downloads base images without authentication. Specifying a **Base Image Connector** is recommended because unauthenticated downloads generally have a lower rate limit than authenticated downloads.

When using Base Image Connector, pushing to or pulling from multiple Docker registries with the same URL prefix \(e.g., https://index.docker.io\) is not supported. This limitation occurs because the second registry's credentials overwrite the first in the Docker config file. This issue does not affect registries with completely unique URLs, such as separate JFrog instances. This limitation does not apply to following build and push steps only on K8 - ACR, GAR, ECR.

**Optimize**

With Kubernetes cluster build infrastructures, select this option to enable `--snapshotMode=redo`. This setting causes file metadata to be considered when creating snapshots, and it can reduce the time it takes to create snapshots. Go to the Kaniko documentation for the [snapshotMode flag](https://github.com/chainguard-forks/kaniko?tab=readme-ov-file#flag---snapshot-mode) for more details.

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

**Docker layer caching and remote cache image**

There are two ways in which you can leverage Docker Layer Caching: **Enable Docker layer caching** \(*'caching'* property\) or **Remote cache image** \(*'remoteCacheRepo'* property\). Go to [Enable Docker layer caching for your build](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/docker-layer-caching.md) for more details.

**Environment Variables \(plugin runtime flags\)**

**Run as User**

With Kubernetes cluster build infrastructures, you can specify the user ID to use to run all processes in the pod if running in containers. Go to [Set the security context for a pod](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-the-security-context-for-a-pod) for more details.

This step requires root access. You can use the **Run as User** setting if your build runs as non-root \(`runAsNonRoot: true`\), and you can run the **Build and Push** step as root. To do this, set **Run as User** to `0` to use the root user for this individual step only.

**Set container resources**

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

Can I run Build and Push steps as root if my build infrastructure runs as non-root?

Go to .

Can I build without pushing?

Go to .

Is remote caching supported in Build and Push steps?

Go to .

How do I fix the kaniko container runtime error: kaniko should only be run inside of a container?

Go to [kaniko container runtime error](../../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/kaniko-container-runtime-error.md).

## Next stepsDirect link to heading(next-steps)
- Go to [Build and push with non-root users](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push-nonroot.md) to configure builds when your security policy does not allow root access.
- Go to [Docker layer caching](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/docker-layer-caching.md) to enable caching for your Build and Push steps.
- Go to [Build multi-architecture images](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-multi-arch.md) to build images for multiple platforms.

| [Previous Build and Push to ECR](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-ecr-step-settings.md) | [Next Build and push with Docker Buildx Bake](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/docker-buildx-bake.md) |

Last updated 5 days ago

Was this helpful?
```
- step:
  type: BuildAndPushGAR
  name: BuildAndPushGAR_1
  identifier: BuildAndPushGAR_1
  spec:
   connectorRef: YOUR_GCP_CONNECTOR_ID
   host: LOCATION-docker.pkg.dev
   projectID: GOOGLE_CLOUD_CONSOLE_PROJECT_ID
   imageName: REPO_NAME/IMAGE_NAME
   tags:
    - <+pipeline.sequenceId>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.