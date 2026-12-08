---
title: "build-and-push-to-docker-jfrog"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-jfrog.md
depth: 6
in_degree: 7
out_degree: 18
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to build and push an image to JFrog Artifactory Docker registries using the Build and Push an image to Docker Registry step
- How to configure a Docker connector for JFrog
- How to publish build metadata to a Docker image in the JFrog Docker Registry

## Before you beginDirect link to heading(before-you-begin)
- **JFrog access**: You need access to a JFrog Artifactory instance with a Docker registry.
- **Harness CI pipeline**: You need a [CI pipeline](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).
- **Docker connector**: You need a Harness configured to your JFrog instance.

This topic explains how to use the [Build and Push an image to Docker Registry step](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md) to build and push an image to [JFrog Artifactory](https://www.jfrog.com/confluence/display/JFROG/JFrog+Artifactory) Docker registries.

For JFrog non-Docker registries, you can use a script in a [Run step](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) to build the artifact, and then use the [Upload Artifacts to JFrog step](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md) to upload the artifact.

With Kubernetes cluster build infrastructures, **Build and Push** steps use [Chainguard's maintained Kaniko fork](https://github.com/chainguard-forks/kaniko/blob/main/README.md) by default. Kaniko can run as non-root in many cases. Root access is only required when your Dockerfile performs privileged operations \(e.g., installing system packages, modifying root-owned directories\).

If your build runs as non-root \(`runAsNonRoot: true`\), and you want to run the **Build and Push** step as root, you can set **Run as User** to `0` on the **Build and Push** step to use the root user for that individual step only.

If your security policy does not allow running as root, go to [Build and push with non-root users](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push-nonroot.md).

### Build and push to JFrog Docker registriesDirect link to heading(build-and-push-to-jfrog-docker-registries)

In your pipeline's **Build** stage, add a **Build and Push an image to Docker Registry** step and configure the for JFrog.

Here is a YAML example of a **Build and Push an image to Docker Registry** step configured for JFrog:

When you run a pipeline, you can observe the step logs on the [build details page](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md). If the **Build and Push** step succeeds, you can find the uploaded image in JFrog.

You can also:
- [Build images without pushing](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md)
- [Build multi-architecture images](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-multi-arch.md)

### Use local tar outputDirect link to heading(using-local-tar-output)

### Step settingsDirect link to heading(step-settings)

These sections explain how to configure the **Build and Push an image to Docker Registry** step settings for JFrog. Depending on the build infrastructure, some settings might be unavailable or optional. Settings specific to containers, such as **Set Container Resources**, are not applicable when using a VM or Harness Cloud build infrastructure.

**Name**

Enter a name summarizing the step's purpose. Harness automatically assigns an **Id** \([Entity Identifier](../../../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md)\) based on the **Name**. You can change the **Id** until the step is saved. Once saved, the **Id** cannot be changed.

**Docker Connector**

Specify a [Harness Docker Registry connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md) configured for JFrog.

To create this connector:
1. Go to **Connectors** in your Harness project, organization, or account resources, and select **New Connector**.
2. Select **Docker Registry** under **Artifact Repositories**.
3. Enter a **Name** for the connector. The **Description** and **Tags** are optional.
4. For **Provider Type**, Select **Other**.
5. In **Docker Registry URL**, enter your JFrog URL, such as `https://mycompany.jfrog.io`.
6. In the **Authentication** settings, you must use **Username and Password** authentication.
  - **Username:** Enter your JFrog username.
  - **Password:** Select or create a [Harness text secret](../../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) containing the password corresponding with the **Username**.
7. Complete any other settings and save the connector. For information all Docker Registry connector settings, go to the [Docker connector settings reference](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md).

**JFROG URLS**

The JFrog URL format depends on your Artifactory configuration, and whether your Artifactory instance is local, virtual, remote, or behind a proxy. To get your JFrog URL, you can select your repo in your JFrog instance, select **Set Me Up**, and get the repository URL from the server name in the `docker-login` command.

Go to the JFrog documentation on [Repository Management](https://www.jfrog.com/confluence/display/JFROG/Repository+Management) and [Configuring Docker Repositories](https://www.jfrog.com/confluence/display/RTF/Docker+Registry#DockerRegistry-ConfiguringDockerRepositories) for more details.

**Docker Repository**

The repo where you want to store the image and the image name, for example, `mycompany.jfrog.io/REPO_NAME/IMAGE_NAME`.

**Tags**

Add [Docker build tags](https://docs.docker.com/engine/reference/commandline/build/#tag). This is equivalent to the `-t` flag.

Add each tag separately.

When you push an image to a repo, you tag the image so you can identify it later. For example, in one pipeline stage, you push the image, and, in a later stage, you use the image name and tag to pull it and run integration tests on it.

Harness expressions are a useful way to define tags. For example, you can use the expression `<+pipeline.sequenceId>` as a tag. This expression represents the incremental build identifier, such as `9`. By using a variable expression, rather than a fixed value, you do not have to use the same image name every time.

For example, if you use `<+pipeline.sequenceId>` as a tag, after the pipeline runs, you can see the `Build Id` in the output.

And you can see where the `Build Id` is used to tag your image in the container registry:

You can use the same expression to pull the tagged image, such as `namespace/myimage:<+pipeline.sequenceId>`.

**Optimize**

With Kubernetes cluster build infrastructures, select this option to enable `--snapshotMode=redo`. This setting causes file metadata to be considered when creating snapshots, and it can reduce the time it takes to create snapshots. Go to the Kaniko documentation for the [snapshotMode flag](https://github.com/chainguard-forks/kaniko?tab=readme-ov-file#flag---snapshot-mode) for more details.

For information about setting other kaniko runtime flags, go to .

**Dockerfile**

The name of the Dockerfile. If you do not provide a name, Harness assumes that the Dockerfile is in the root folder of the codebase.

**Context**

Enter a path to a directory containing files that make up the [build's context](https://docs.docker.com/engine/reference/commandline/build/#description). When the pipeline runs, the build process can refer to any files found in the context. For example, a Dockerfile can use a `COPY` instruction to reference a file in the context.

**KUBERNETES CLUSTER BUILD INFRASTRUCTURES**

Kaniko, which is used by the **Build and Push** step with Kubernetes cluster build infrastructures, requires root access to build the Docker image. If you have not already enabled root access, you will receive the following error:

`failed to create docker config file: open/kaniko/ .docker/config.json: permission denied`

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

### Publish build metadata to a Docker image in JFrog Docker RegistryDirect link to heading(publish-build-metadata-to-a-docker-image-in-jfrog-docker-registry)

Use the Harness plugin to publish build metadata to a Docker image in the JFrog Docker Registry. It is useful for tracking and managing Docker builds in Artifactory, ensuring that all relevant build information is stored alongside your images.

For example:

**Plugin specification**

The plugin specification includes the following settings:
- **connectorRef**: Harness Connector for the container registry where the plugin image is located.
- **image:** The Docker image containing the plugin to publish build info. For this example, it is `plugins/artifactory-publish-docker-buildinfo`.

Settings:
- **access\_token**: The access token for authenticating with Artifactory. In the example above it is retrieved from Harness secrets manager.
- **url**: The URL of the Artifactory instance where the build info will be published.
- **build\_name**: The name of the build, typically set to the pipeline name.
- **build\_number**: The build number, typically set to the pipeline execution ID.
- **build\_url**: The URL to the pipeline execution in Harness, allowing quick access to the build details.
- **docker\_image**: The Docker image for which to attach the build metadata, including its tag.

[Plugin on Dockerhub](https://hub.docker.com/r/plugins/artifactory-publish-docker-buildinfo/tags)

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
- Go to [Upload Artifacts to JFrog](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md) to upload non-Docker artifacts to JFrog.

| [Previous Build and Push to GHCR](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-ghcr.md) | [Next Build multi-architecture images](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-multi-arch.md) |

Last updated 5 days ago

Was this helpful?
```
- step:
  type: BuildAndPushDockerRegistry
  name: Build and push to JFrog Docker
  identifier: Build_and_push_to_JFrog_Docker
  spec:
   connectorRef: YOUR_DOCKER_CONNECTOR_ID
   repo: domain.jfrog.io/REPO/IMAGE
   tags:
    - <+pipeline.sequenceId>
```
```
- step:
  identifier: metadata
  name: Artifactory - Publish build info to JFrog Docker Registry
  type: Plugin
  spec:
   connectorRef: account.ArtifactoryDocker
   image: plugins/artifactory-publish-docker-buildinfo
   settings:
    access_token: <+secrets.getValue("org.artifactory_token")>
    url: https://artifactory.customer.com/artifactory/
    build_name: <+pipeline.name>
    build_number: <+pipeline.executionId>
    build_url: <+pipeline.executionUrl>
    docker_image: artifactory.customer.com/DOCKER_REPO/IMAGE_NAME:TAG_NAME
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.