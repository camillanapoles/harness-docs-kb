---
title: "build-and-push-to-docker-jfrog"
path: /continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-jfrog.md
depth: 5
in_degree: 3
out_degree: 17
images_b64: 3
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to build and push an image to JFrog Docker registries
- How to publish build metadata to a Docker image in JFrog Docker Registry

## Before you beginDirect link to heading(before-you-begin)
- **JFrog Artifactory access**: You need access to a JFrog Artifactory instance with a Docker registry.
- **Harness CI pipeline**: You need a [CI pipeline](../../../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).
- **Docker connector**: You need a Harness configured to your JFrog instance.

This topic explains how to use the [Build and Push an image to Docker Registry step](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md) to build and push an image to [JFrog Artifactory](https://www.jfrog.com/confluence/display/JFROG/JFrog+Artifactory) Docker registries.

For JFrog non-Docker registries, you can use a script in a [Run step](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) to build the artifact, and then use the [Upload Artifacts to JFrog step](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md) to upload the artifact.

With Kubernetes cluster build infrastructures, **Build and Push** steps use [Chainguard's maintained Kaniko fork](https://github.com/chainguard-forks/kaniko/blob/main/README.md) by default. Kaniko can run as non-root in many cases. Root access is only required when your Dockerfile performs privileged operations \(e.g., installing system packages, modifying root-owned directories\).

If your build runs as non-root \(`runAsNonRoot: true`\), and you want to run the **Build and Push** step as root, you can set **Run as User** to `0` on the **Build and Push** step to use the root user for that individual step only.

If your security policy does not allow running as root, go to [Build and push with non-root users](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push-nonroot.md).

### Build and push to JFrog Docker registriesDirect link to heading(build-and-push-to-jfrog-docker-registries)

In your pipeline's **Build** stage, add a **Build and Push an image to Docker Registry** step and configure the for JFrog.

Here is a YAML example of a **Build and Push an image to Docker Registry** step configured for JFrog:

When you run a pipeline, you can observe the step logs on the [build details page](../../../../../continuous-integration/use-harness-ci/use-harness-ci/viewing-builds.md). If the **Build and Push** step succeeds, you can find the uploaded image in JFrog.

You can also:
- [Build images without pushing](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md)
- [Build multi-architecture images](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-multi-arch.md)

### Local tar outputDirect link to heading(using-local-tar-output)

In scenarios where pushing a Docker image to a registry is not feasible, you can generate a local tarball of the built image instead. This approach is particularly useful for situations like local testing or when registry access is unavailable during the build process.

Once the tarball is generated, you can use a Security Testing Orchestration \(STO\) step, such as Aqua Trivy, to scan the image for vulnerabilities. This workflow ensures that images are built and scanned effectively, even without access to a remote registry.

Here is a sample partial pipeline that demonstrates how build the image, generate the tarball, and push it to the registry:

The `PLUGIN_NO_PUSH: "true"` environment variable prevents the image from being pushed to the registry.Here is a sample partial pipeline that demonstrates how build the image, generate the tarball, but skip pushing it to the registry:
- The local tar output feature is available only when using Kaniko as the build tool, which is commonly used in Kubernetes environments.
- While the above examples show a push to a Docker registry, you can easily repurpose it for other registries by updating the step type, connector, and other relevant fields.

### Step settingsDirect link to heading(step-settings)

These sections explain how to configure the **Build and Push an image to Docker Registry** step settings for JFrog. Depending on the build infrastructure, some settings might be unavailable or optional. Settings specific to containers, such as **Set Container Resources**, are not applicable when using a VM or Harness Cloud build infrastructure.

**Name**

Enter a name summarizing the step's purpose. Harness automatically assigns an **Id** \([Entity Identifier](../../../../../harness-platform/use-harness-platform/references/entity-identifier-reference.md)\) based on the **Name**. You can change the **Id** until the step is saved. Once saved, the **Id** cannot be changed.

**Docker Connector**

Specify a [Harness Docker Registry connector](../../../../../harness-platform/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md) configured for JFrog.

To create this connector:
1. Go to **Connectors** in your Harness project, organization, or account resources, and select **New Connector**.
2. Select **Docker Registry** under **Artifact Repositories**.
3. Enter a **Name** for the connector. The **Description** and **Tags** are optional.
4. For **Provider Type**, Select **Other**.
5. In **Docker Registry URL**, enter your JFrog URL, such as `https://mycompany.jfrog.io`.
6. In the **Authentication** settings, you must use **Username and Password** authentication.
  - **Username:** Enter your JFrog username.
  - **Password:** Select or create a [Harness text secret](../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) containing the password corresponding with the **Username**.
7. Complete any other settings and save the connector. Go to the [Docker connector settings reference](../../../../../harness-platform/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector/docker-registry-connector-settings-reference.md) for all Docker Registry connector settings.

**JFROG URLS**

The JFrog URL format depends on your Artifactory configuration, and whether your Artifactory instance is local, virtual, remote, or behind a proxy. To get your JFrog URL, you can select your repo in your JFrog instance, select **Set Me Up**, and get the repository URL from the server name in the `docker-login` command.



Go to the JFrog documentation on [Repository Management](https://www.jfrog.com/confluence/display/JFROG/Repository+Management) and [Configuring Docker Repositories](https://www.jfrog.com/confluence/display/RTF/Docker+Registry#DockerRegistry-ConfiguringDockerRepositories) for details.

**Docker Repository**

The repo where you want to store the image and the image name, for example, `mycompany.jfrog.io/REPO_NAME/IMAGE_NAME`.

**Tags**

Add [Docker build tags](https://docs.docker.com/engine/reference/commandline/build/#tag). This is equivalent to the `-t` flag.

Add each tag separately.



When you push an image to a repo, you tag the image so you can identify it later. For example, in one pipeline stage, you push the image, and, in a later stage, you use the image name and tag to pull it and run integration tests on it.

Harness expressions are a useful way to define tags. For example, you can use the expression `<+pipeline.sequenceId>` as a tag. This expression represents the incremental build identifier, such as `9`. By using a variable expression, rather than a fixed value, you do not have to use the same image name every time.

For example, if you use `<+pipeline.sequenceId>` as a tag, after the pipeline runs, you can see the `Build Id` in the output.

![][img-1]

And you can see where the `Build Id` is used to tag your image in the container registry:

![][img-2]

You can use the same expression to pull the tagged image, such as `namespace/myimage:<+pipeline.sequenceId>`.

**Optimize**

With Kubernetes cluster build infrastructures, select this option to enable `--snapshotMode=redo`. This setting causes file metadata to be considered when creating snapshots, and it can reduce the time it takes to create snapshots. Go to the Kaniko documentation for the [snapshotMode flag](https://github.com/chainguard-forks/kaniko?tab=readme-ov-file#flag---snapshot-mode) for details.

Go to for setting other kaniko runtime flags.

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

![][img-3]

**Target**

The [Docker target build stage](https://docs.docker.com/engine/reference/commandline/build/#target), equivalent to the `--target` flag, such as `build-env`.

### Docker layer caching and remote cache imageDirect link to heading(docker-layer-caching-and-remote-cache-image)

There are two ways in which you can leverage Docker Layer Caching: **Enable Docker layer caching** \(*'caching'* property\) or **Remote cache image** \(*'remoteCacheRepo'* property\). Go to [Enable Docker layer caching for your build](../../../../../continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/docker-layer-caching.md) for details.

**Environment Variables \(plugin runtime flags\)**

**Build and Push** steps use plugins to complete build and push operations. With Kubernetes cluster build infrastructures, these steps use [Chainguard's maintained Kaniko fork](https://github.com/chainguard-forks/kaniko/blob/main/README.md). With other build infrastructures, these steps use [drone-docker](https://github.com/drone-plugins/drone-docker/blob/master/README.md).

These plugins have a number of additional runtime flags that you might need for certain use cases. Go to the [Kaniko plugin documentation](https://github.com/chainguard-forks/kaniko/blob/main/README.md) and the [drone-docker plugin documentation](https://plugins.drone.io/plugins/docker) for the flags.

In **Environment Variables** for your step, add the environment variable `PLUGIN_BUILDX_OPTIONS` to pass any [supported options](https://docs.docker.com/reference/cli/docker/buildx/build/#options) to the buildx command used by the build and push steps.

How you configure plugin runtime flags depends on your build infrastructure.

Set plugin runtime flags with Kubernetes cluster build infrastructure

When using the built-in **Build and Push** steps with a Kubernetes cluster build infrastructure, you can use the **Environment Variables** setting to set kaniko plugin runtime flags.

Unlike in other Harness CI steps, the **Environment Variables** setting in **Build and Push** steps *only* accepts the known kaniko plugin runtime flags. You must set other types of environment variables in your Dockerfile, build arguments, or as stage variables, depending on their usage and purpose in your build.

In **Environment Variables**, you must input a **Name** and **Value** for each variable. Format the name as `PLUGIN_FLAG_NAME`.

For example, to set `--skip-tls-verify`, add an environment variable named `PLUGIN_SKIP_TLS_VERIFY` and set the variable value to `true`.

To [build without pushing](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md), use the `no-push` kaniko flag.

**STAGE VARIABLES**

Previously, you could set some kaniko runtime flags as . If you had done this *and you are using Kubernetes cluster build infrastructure*, then Harness recommends moving these kaniko plugin stage variables to the **Environment Variables** in your **Build and Push** step. Do not change non-kaniko plugin variables, such as `PLUGIN_USER_ROLE_ARN`.

For other types of environment variables \(that are not Build and Push plugin runtime flags\), stage variables are still inherently available to steps as environment variables. However, where you declare environment variables depends on their usage and purpose in your build. You might need to set them in your Dockerfile, build args, or otherwise.

However some flags still require using a stage variable:
- `ignore-path`: Set this flag to ignore a comma separated list of file paths when taking an image snapshot. Required when ignoring multiple paths.

Format these stage variables as `PLUGIN_FLAG_NAME`.

Set plugin runtime flags with other build infrastructures

With Harness Cloud, self-managed VM, or local runner build infrastructures, you can set *some* drone-docker plugin runtime flags as stage variable.

Currently, Harness supports the following drone-docker flags:
- `auto_tag`: Enable auto-generated build tags.
- `auto_tag_suffix`: Auto-generated build tag suffix.
- `custom_labels`: Additional arbitrary key-value labels.
- `artifact_file`: Harness uses this to show links to uploaded artifacts on the [Artifacts tab](../../../../../continuous-integration/use-harness-ci/use-harness-ci/viewing-builds.md).
- `dry_run`: Disables pushing to the registry. Used to [build without pushing](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md).
- `custom_dns`: Provide your custom CNS address.

To set these flags in your Build and Push steps, add formatted as `PLUGIN_FLAG_NAME`.

For example, to set `custom_dns`, add a stage variable named `PLUGIN_CUSTOM_DNS` and set the variable value to your custom DNS address.

Mounting Docker Secrets

Harness now allows mounting Docker build secrets securely in 'Build and Push' steps. This feature enables you to pass sensitive data such as credentials or configuration files during Docker builds, either as environment variables or file-based secrets. It ensures secure handling of secrets, reducing the risk of exposing sensitive information.

**USE CACHING AND KUBERNETES REQUIREMENTS**
- This feature is currently configurable only through YAML.
- On non-Kubernetes build infrastructures \(Harness Cloud, self-managed VM, local runner\), you must set `caching: true` on the step. With `caching: false` \(the default\), the step uses the plain docker plugin, which silently drops `envDockerSecrets` and `fileDockerSecrets` without emitting any `--secret` flag. Setting `caching: true` activates the buildx plugin, which supports secret mounts.
- In Kubernetes, unlike other build infrastructures \(e.g., Harness Cloud\), "Build and Push" steps default to Kaniko rather than Buildx. To enable this feature in Kubernetes, you must enable the feature flag `CI_USE_BUILDX_ON_K8`. Additionally, note that Kubernetes build infrastructure using Buildx requires privileged access.

Using Local Tar Output

**Run as User**

With Kubernetes cluster build infrastructures, you can specify the user ID to use to run all processes in the pod if running in containers. Go to [Set the security context for a pod](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-the-security-context-for-a-pod) for details.

This step requires root access. You can use the **Run as User** setting if your build runs as non-root \(`runAsNonRoot: true`\), and you can run the **Build and Push** step as root. To do this, set **Run as User** to `0` to use the root user for this individual step only.

**Set Container Resources**

Set maximum resource limits for the resources used by the container at runtime:
- **Limit Memory:** The maximum memory that the container can use. You can express memory as a plain integer or as a fixed-point number using the suffixes `G` or `M`. You can also use the power-of-two equivalents `Gi` and `Mi`. The default is `500Mi`.
- **Limit CPU:** The maximum number of cores that the container can use. CPU limits are measured in CPU units. Fractional requests are allowed; for example, you can specify one hundred millicpu as `0.1` or `100m`. The default is `400m`. Go to [Resource units in Kubernetes](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#resource-units-in-kubernetes) for details.

**Timeout**

Set the timeout limit for the step. Once the timeout limit is reached, the step fails and pipeline execution continues. To set skip conditions or failure handling for steps, go to:
- [Step Skip Condition settings](../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Step Failure Strategy settings](../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)

### Conditions, looping, and failure strategiesDirect link to heading(conditions-looping-and-failure-strategies)

You can find the following settings on the **Advanced** tab in the step settings pane:
- [Conditional Execution](../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md): Set conditions to determine when/if the step should run.
- [Failure Strategy](../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md): Control what happens to your pipeline when a step fails.
- [Use looping strategies](../../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md): Define a matrix, repeat, or parallelism strategy for an individual step.

### Publish build metadata to a Docker image in JFrog Docker registryDirect link to heading(publish-build-metadata-to-a-docker-image-in-jfrog-docker-registry)

Use the Harness plugin to publish build metadata to a Docker image in the JFrog Docker Registry. It is useful for tracking and managing Docker builds in Artifactory, ensuring that all relevant build information is stored alongside your images.

For example:

### Plugin specificationDirect link to heading(plugin-specification)

The plugin step uses the following fields:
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

You can securely perform SSH-based operations in your Docker builds, such as cloning private Git repositories, by mounting an SSH key into the build using Docker BuildKit's `--ssh` feature. The SSH key is mounted only during the build process and is never baked into the final image.

Below is a full working Harness CI pipeline example:

## Key pointsDirect link to heading(key-points)

Keep the following in mind when you use this pattern:
- `--mount=type=ssh,id=sshkey` in the Dockerfile matches `--ssh=sshkey=/harness/id_ed25519` in `PLUGIN_BUILDX_OPTIONS`.
- The SSH key comes from the Harness Secrets Manager, as shown in the **SSH Key Prep** step above where a file secret is used to create `/harness/id_ed25519`. It is mounted only during the build.
- In this example, **cloneCodebase** is set to `false` because the Dockerfile is created in the pipeline itself. In your own pipelines, set this to `true` if your Dockerfile \(or other build context files\) is stored in a repository that Harness needs to clone before the build.

## TroubleshootingDirect link to heading(troubleshooting)

What drives the Build and Push steps? What is Kaniko?

Go to .

Can I run Build and Push steps as root if my build infrastructure runs as non-root?

Go to .

Can I build without pushing?

Go to .

## Next stepsDirect link to heading(next-steps)
- Go to [Upload Artifacts to JFrog](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md) to upload non-Docker artifacts to JFrog.
- Go to [Build images without pushing](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md) to configure a build that skips the push step.
- Go to [Build multi-architecture images](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-multi-arch.md) to build images for multiple platforms in one pipeline.

| [Previous Build and Push to GHCR](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-ghcr.md) | [Next Build multi-architecture images](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-multi-arch.md) |

Last updated 1 month ago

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
  type: BuildAndPushDockerRegistry
  name: BuildAndPushDockerRegistry_1
  identifier: BuildAndPushDockerRegistry_1
  spec:
   connectorRef: docker_connector
   repo: dockerhub/image_name
   tags:
    - linux-amd64
   caching: false
   dockerfile: ./docker/Dockerfile
   envVariables:
    PLUGIN_TAR_PATH: /harness/image_name.tar
- step:
  type: Run
  name: Run_2
  identifier: Run_2
  spec:
   shell: Sh
   command: ls /harness
```
```
- step:
  type: BuildAndPushDockerRegistry
  name: BuildAndPushDockerRegistry_1
  identifier: BuildAndPushDockerRegistry_1
  spec:
   connectorRef: docker_connector
   repo: dockerhub/image_name
   tags:
    - linux-amd64
   caching: false
   dockerfile: ./docker/Dockerfile
   envVariables:
    PLUGIN_TAR_PATH: /harness/image_name.tar
    PLUGIN_NO_PUSH: "true"
- step:
  type: Run
  name: Run_2
  identifier: Run_2
  spec:
   shell: Sh
   command: ls /harness
```
```
       - step:
         identifier: buildandpush
         name: buildandpush
         type: BuildAndPush---
         spec:
          ...
          envVariables:
           PLUGIN_SKIP_TLS_VERIFY: true
```
```
variables:
 - name: PLUGIN_CUSTOM_DNS
  type: String
  description: ""
  required: false
  value: "vvv.xxx.yyy.zzz"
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
```bash
pipeline:
 projectIdentifier: YOUR_PROJECT_ID
 orgIdentifier: YOUR_ORG_ID
 tags: {}
 stages:
  - stage:
    name: Build
    identifier: Build
    type: CI
    spec:
     cloneCodebase: false
     execution:
      steps:
       - step:
         type: Run
         name: Create Dockerfile
         identifier: Run
         spec:
          connectorRef: account.harnessImage
          image: alpine
          shell: Sh
          command: |-
           mkdir docker

           cat > Dockerfile <<- "EOF"
           FROM node:20-slim AS base
           RUN apt-get update && apt-get install git -y
           RUN mkdir -p ~/.ssh && ssh-keyscan github.com >> ~/.ssh/known_hosts
           RUN --mount=type=ssh,id=sshkey git clone git@github.com:GITHUB_ORG/PRIVATE_REPO.git
           RUN ls -lR PRIVATE_REPO
           EOF

           cat Dockerfile
           mv Dockerfile docker/

           ls -al /harness
           # docker pull harness/buildkit:1.0.1
       - step:
         type: Run
         name: SSH Key Prep
         identifier: SSH_Key_Prep
         spec:
          shell: Sh
          command: |-
           cat << EOF > /harness/id_ed25519
           <+secrets.getValue("SSH_KEY")> # SSH_KEY is a file secret containing the private SSH key
           EOF
           chmod 400 /harness/id_ed25519
       - step:
         type: BuildAndPushDockerRegistry
         name: Build and Push Image
         identifier: Build_and_Push_Image
         spec:
          connectorRef: DOCKER_CONNECTOR
          repo: DOCKER_ORG/DOCKER_REPO
          tags:
           - multiarch
          caching: true # Required to enable BuildKit/buildx; without this, buildx will not be used
          dockerfile: docker/Dockerfile
          resources:
           limits:
            memory: 1Gi
            cpu: 750m
          envVariables:
           PLUGIN_BUILDX_OPTIONS: "--ssh=sshkey=/harness/id_ed25519"
         when:
          stageStatus: Success
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
    when:
     pipelineStatus: Success
    description: ""
 identifier: SSH_Dockerfile_Example
 name: SSH Dockerfile Example
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
[img-2]: data:image/png;base64,AAAAGGZ0eXBhdmlmAAAAAG1pZjFtaWFmAAAA0m1ldGEAAAAAAAAAIWhkbHIAAAAAAAAAAHBpY3QAAAAAAAAAAAAAAAAAAAAADnBpdG0AAAAAAAEAAAAeaWxvYwAAAABEAAABAAEAAAABAAAA8gAASnwAAAAjaWluZgAAAAAAAQAAABVpbmZlAgAAAAABAABhdjAxAAAAAFZpcHJwAAAAOGlwY28AAAAUaXNwZQAAAAAAAAL/AAAB+gAAAAxhdjFDgT9AAAAAABBwaXhpAAAAAAMKCgoAAAAWaXBtYQAAAAAAAAABAAEDAYIDAABKhG1kYXQSAAoKP+Yv78l4CGg2gDLqlAFmhVI3SS0b/v9AP8AQQAhcAAAAAABxxxwQQRUAAG8b4csYb/OmdmCvk3iDtveYa4SDvpx37fhPyDX4+fj6PPPJcpTKa3Il21wIV3lZ1Jc6QyFmnpgx7P/89SS0oAAn+YFKgvNl1TT+c01hSg+fQdIvbBpvNKUtBZKzAMZ/7pna2X4GLWtgST3xeX2mWFK1ZeeqY6xr+SVY1V2AH56zNLmBON8ygekLBMGXSEktlbGto2ZrEad16fjIHkkKm43UJ3IwPMqQO3f/K1t/jImEiD4vu+iEy2JtcNvUEUeS/xX+Tp16TQWFsQhwFsVL/31zkWqR0nAsdfhmD7UuSw9vh64C6/Je3mOKOC3VEeaXtML3/mie/Jx9cuozPg0a5THKkoTIVh+Za+CpqQL7VSuDuXaX3JPW5ymI8fntabWTKt8H0B8Gd+57O7q/eJwiga54cJIjI5JS8UuX/DSBLZZ4rsyCGmQ8zx/cmoODfXvTgDxyPBqPmBZIjf2XGTK0hg/ibFxwxxqzu8CFhJB2O5ibtuUgl+BgdRi5XLt4KfA/FtbRpmvU77FEC6ykT3oPkcQiGTJZDe29t/LuGDGhC8Al1P/faoSWmKOuhGrel0oZQnhCEb0aKqoIMZw8Qtkej4W7zZGuqF3kdG+sF0wLytXR9J8dXLjDhm13eM+0UrDT6Rss0ky332Bt1sokiDXR5AUENTDuMkhclr2O0NRZMXl4wVlma1Vcb/3uI7SBMQcVK5nMdGCCVk99vTKvGlV8LyRemlYFe4eWVB3HpI7SI8WXhXqu9seke1SMyMbcep/+ivBfAHGH4/WX8BpdA45kHoqLIu2jVejKmG8OZwmwVRClEY3a7CpZcQ7K6LGjVQjKSwUheVZ904IJL64yYDPjHDam3gEU5B/JEMq38T2oPmXHqTz3mg92dxeBqCfmht8z7nRxKZk/v/Hj/tSHn5KCQJdQ3FI4Q8NWi4JH/9S+mbNzYn7Y0kZkX6kFIKSjKVAweHqpPbiQnF39HpHrXqDzAIrmIwUTULbNTRR5D2VYUy2d0wpt+oqS7n+7pv71i87ajPTZ/UwBhwNySjemE+c+UEWEwihJYDRtkPPBYL4VbI/lPNOQWOZsbVEk3OwGe+e/L2Ghgs1CpF0J0tyb/PvgpRjOu5i2/8EOGMe5Phi9/1gS3AlEd5P/QwZ4jo8BnEoEFkaqfKJ4+o3Zyq8Bn2iQdfxTTqhajjhAeLCxz2T2OzfmMPPPppZPeqU+34zZPrjXeLsllT4uPjtfzb8i8OMT4RxLQKNqQRmPJXn1TXvyRk3AtHn0aV2kF+w/KTNj8Ef0Bx33R2NNySC5DSL/8419qkY9gxcGF/1DYzkmJFZg7pge8TuHgWI6B27db71vzYqJ6L4K0ZsRvYXsoxntAKgvD0Rfhd77vfBVwPqmzlRgneDsaH4xoogkiAI6wR/843aFSJwltL/c0rrTZXVi4kxu+pOmDNSh/mxlGxC8acLWzaMqE9z2G4jgl13wGjeR50rvgvIr0oVDLZ7xlci8MocUmAZZUD0XobKe9jDBdp5S/OOgjgIGS/NgRenoUsCSIFFZWPD36XzJ5CWBY39Qjn2GkmP4YEsVVrHVTzg2fY1zt/kAKAtRG6jwAYm0nIublHxpj9dFyDJDqowDfPJwMYUUKTJ4fUSV2O4yXCFHhRhL1H9Q+wSxNKT5Y66M4veclfU9/MpIESqNgNcZKHhbL5csaubwymBNnX3f0tNpAo5pOrNk40t6oiHz9s8HbMnMePD+q0cQTra72Fll+YTM1Wj4FRjyLBzmgJ68cJmi6LWgopjWXX7dbo2Ylt5POkz7UeStKlv2lH5JYpqPcNSF7khUEWoH1be+Upd+EinJT6SUQZMfVah+xnqmPSvsaZLRs+haxNZ4YTHL8Mymcx4gDBAklac5FQIOc+zQyrsI8M6xH2POIdkRqqsAVaK3mnjpL49EWkFBGWCCFJK40sYQNLsbd7Q3K7nVuQ65XwoP1tHZAv7rMNwMm8J36Jy63Q2IaB2fpJIi4e8FT8khrwYuSJFxmTMqvGvwvEJ5hROUoyW96DYlMPjZ/QC72gM+tNBlsLaLRiP4NCvZyDNsvA/a+/GGBf3JMMDrhdQTbglQnIcKLjZLhwKSXa4+Z1odXVwLh3w4X3k2bi32B/9eluC3Wm3f0hDhWfT2b8I9kQfUcvpvDUDb76yt7SFyAc41IJK7RL1s7vtXA2UOqiwOoFcOw0tOlHAnsxhP4Me0p8urR4rgdLVASZ3SHISjOMSrmicFEPesebXBi3/vdUdCa2F99eBxemVy+2SBg8ihh3zo/JbyxKV45AklRWTmTLDTc5aa0vjSyf3IPs1X5tqkVoNtr+Xz+SChDMSt1c77CsWwzYjXYiNNxYDo87jLqkqmwc4e9OFXQ1brY8Q4JVYZhn7pAwvaluq4bAvW54X+Hi8pZmsYzLQj31Tr65+a1sCqL7IBotnw18GlFuiKlDLnWLd6AVpeXORMbTMON92+LcbQR84FatgNp9eiQNf8IQLWrZKUmRNTRwi9uUx8tiqfuKmlPee1wBdV7XhOe2xjRc32VEO7Evy04HqPg2dhf3gBS0o4dV7no5nrcYtHT6ErN25JDLLqhOu2mpbNl3lepVPZ/24XHIAdHgh9RZPu7zuR0ZmaNsVJmOYEsnGffthQ48okpPYF8J/BK1+PCAUx0t/p74i7vrwiMSspv8iQx1RmNCs20G/BxpHk734p2SuRIFIZ+EDlj2uRWhXuFCNTjtXe4bElwwNeo3JE3iHookmH4fL+yb5A1svlACO6aAJ+RvANJ7C9ONuInzod+ny7lOAfPm7Gj9vEYQiMWWvE5iP3BBXcu2lUEhaWyyVt4GgLje7cXne2jkJj638EOMo+Iw4AmGXnd4GuwsJ+i9T8mqlIdQGY5LmeCMUE1LMkAcHKm9jXh6VfmNffdWqDNGpRnVYnM93cLqBFSqlH0veiL3E4VIaLU/NrsV6aKadgevrI42B4Ex03xrhzMzdLrEY+zqjMaW7L9JAb3GdvfyyjzjXxiVt3ixwig819m6914pwWnZH8eZPJxjOTr5tfuvfIZXEhRqc/krdzhDpVl0ahIcKZUUIZ+ZRKgE4YmHrNtR+XASyn//Vzj9QDfuCE0DrEqFDJAha81HwoKOQxcv3vVRIgO6GW+UldbS4lwOgJXxwNAyXqx2nEyM479Fh7BzhMAc5f2rY12TStVggTvVlg9Q66dkswjOlbMKXmsI8NLwNkeN4lYQxsKjDgr6rIocpdhP7Uqn0d8On1bEQmHo3ngUii1F8IAmwIZdEhs+k1yTuxKciZTWW5M9qEMW9AbYnQLKXY82+VIoDbt9HeEqyYVo4cJTZOZg3bUIWti5piu4aDz+xbGXXXIk1D1dL9+Ia6+h3G2d9Ltbqfxp418lxABQzSyIANJ/zYyFUMsRtWv7HcNEPWBHrLFYW56W2smRNDTXPjFTyPj4yu7zbMFi9m2Dsc1dnuvq80cnOrvLiScG9ru0dr1Qo7feozCycej1KBgVw3yqdcqXEw6GJgAkZCXvPIowDYUaDX72sxSO0dLt1buCfePhXlIt9oDAukSpLcNdPw+CA/IYX1darAJMQ7/QR6dhU4a+i5yCLPG1eIXrOlVINGe85+Bs2gHoJ7FVB/M+1Q0MGI1rHiRPA9qyEVulUAEmI01J6V8iFAoxFI3u9VJxvgYBGDHulmiH6fs6UrxYPCU3s3+utWbHaxafzF6aHkU5QMXnTdRLEIpzxLE7b7wzlTAoAf8+jITMIQfaAIPE82LbwELlm1ND7wSjj7BYvMGqGhdQlJ77dM+XBdg9I+gMFL2scqBBQz0VmKJYzkmgGReMUQJGsKE6zdq7loM10jSbeCdISjWB9jqYjEUPPERz4JrNv3kGzAXF8FOnSlBH3BJGa1kr9VJd95iywrVs2jFw97HQywSus42ln14IPPq1wanpBLrk5WDrn1oIUDrkhXMQVTX602po99H8vud+0Sk4f6LeGluLQZhIwETCwvY2meXxj9ZSojkIeQzpucIBwW6zVvIO7KD/6luKcC3sNHPel8tj18e+QXYhadl4NGmnNATjaNxZOfa5ZcJXlA1lBZiGo9v1zKqhe3mNphktyZEJvzixF9X/NVM39OUB3+BcLsnUkyqurT7KzEszOXd6ugs7vLAOI+bOGZNYPiywDT1EZlJFnoeUWT9KM7oANT6awsjRdhp03pzJsdiFVj/POq+a/VFLmNXh3qVEvf2eeCP3faTCjDGaXLo5WBVGefI+XtJapk93OTnM/yc/SD8MzgFUmJPGc8R7cHGUq3AiWrcCaOjLiQ0H7AYw7HWSncC/kgEXmTsKO4E33fSiMNCXgEoSbE3XB+Sek2Wr7RDXHzVBO8mfnsqimwW4WRDzF0+GgB96AR6KH2RZJpw5hmn/JPd7McytN42NDq3XFrq1eGaTwevOY7ExpDtnTWetdhil6UE3bf7sY7KetqekY3JaubxGaheM+e6jZOUTjSSr34FKXL9EXDp7NsMsPfGfni5Tag0AXN/Mj94Sg88R/JcSgmPiyqYmdJ40tU2FrZreSrG0f2g9TQ3JuJjZxsr3C5/OC4KAWYw0hCk8cMb3xKXnCEC8s0+P/HsY2dgWf0KpGd4GpaqLncDfBZwR/CyZDINvuwxEkPqOH45OfwkQxuD0qh6Rl+siJvPiqv3Vqpmpg0swTnOV4BqsaIvaUQcWAyLn4JXdqb7JJn0y/fYdMG9iNFw8PAbZpVc0tFZchl+trxjSexfMRaLyqIXv+oG5+kX+uQkPOykDjCJ5ey9yrojtCN8ynxzdp3SIsC/p6cTypPxKrCZs+lwpDsKO5+zMC7MVr9MiwTgW00QBZWIKm4oSYmk+EH0cxoxzFVOWZRml6S//i+AIYAtW6bBjyIcfTdEEXNLlEdAQAIGRxSueK9XD/QyU2Ol6ADZS3sKfLMB5LhYRRM63OWDeglpHWp8k3jIUQBoNmziFDTgjzdK3xbXhHjSp+0YVvoJnHQ9fIdGSkRcknvEbrOtLKo1We9fxbTwONZ9JKzd+nsbXuxlJzXpLVRjQDjiKV9dR9MEQnEcHefYMfW1FnZF9r01fwTobAt7ZVSvG+ZmuNlLFu9aSVoCZJR0Pc9WwxjsPEGMBaj7WtIfH7xdDHPxBzNSfY9wEjW97wW8x+cY2tEhkyIPchbAaLqb6N8Z4WJNDTD8urttrtJPC5kmZkxD+ptSOHfPARHmMbKztPaZC332gQga+nUX/dO1rsTsUqSZ62L1T8uiauTralOOfwE4mpGxabJgz24wUHU5qnojTPQOmo3d02lp/Id3l2xUXFnEW9SCnLbxM4LVltZgFbT3us32ZB9+NVcfL3c/YlAxTekg5CccI+lXm6Qbf6cr+z0iNlcMwdpRBqt2ZF+tVDfVItHcgldHPEqx7UFHctvRqBlYIu3BLkXWem161a2p1sJ/pVjMW7DuriW8JwwFVko5u1GuERwVdATuLWDrIhDeJkmQDZinwr9oyWCvpiCsWpuGI36g/E5sYJofvoweteTuvcf3x+Xb1OHMx6QLZzjgXbK4DIbsVYfWL/YnhXV/WdVCPZlnXoHGYzvn9j4Hnph7Q742HkzfITiUobUjrcozykONR8hg6WiNRhI54XUE/VNFEIrPCk2ofe0zkkVZ0O2DGqWCK1Dml79BNXWh8+9IdsfOgAc1b4U918qTlC/uga1rFXbVOq8V5nupRD3ynGIqPySxoffC3YAHdHKozSvAYb0WO9QqE+iQEgOlJL8c35jDq0ekpiPQh7JYw6XrVVUa+jainQvXkCZNob8LrZgd3ZrHfSkrpz1xJBFM3gdd0qx5ifWUCU22Ab5g3HLTiYDlRMX/dwgKWtRxdXk8OpX4mUL6zlfaPYFGS2gD1J7WApNTs3I4NTqjebCx11d7rErit1I4bXmbyBpSalpUv+XKWZh25VbCiboVGXGL3kI2WbsssxiTB8A/cCyAeW1Q8CMDDTqYcCQIN6s/avr5oCX2COdhyNPQNUEfF5f74K9y1H3x+gIsD7aDaf64ouCXaSAEFsgdSqR12PFJbpvbpTug8Weo1NVrcizoq7vzrDUcBUXGJZwZY8N5JfKkSmNYd7ODeitG160gJDCOaO63DFMcS0M6Apx6qc9Nrf+6mwSNC3dIXgv93nGkudfrjKZ+EWNwQ350exyT0bRGZIJbb+o89XdAQraOEQ03SGc6EuVBfboL8cf5TxMlEjblRP2OpEKN6jPP/wG7Inxt6OwlZntdTZzlDDIk+ZRAHQFaFnFh+bJDgFvtKc2nWd7Gwdf7uXVNEmP8q8EazGGHKkR6VsQoySH1Qmwg/QuiYwzee4cpvLtLHf8XhRl16ta/K8I8MaKLSJTm1osXNnlEQnyDTH1T9LOVX0jek43vDuV35TouMl58VF1Qt619s5lDMiImlyUtKY5Yj+s98UGMi8kANl5LKijeLYfhwUTTmFO6waDLludO6UACrJx7SsZ1rKtwiQDZl35OazrCoDdX+HQM3O6LhraorXXusETCv9JasUGBqSkUM3feYi/L2+jr5BBmIKs/ydBQ+r+6weDGuJ3L/IgOGOhL5V//8PWAllTZK2ryB1Aj9oLt3j5Dq2V9XRd+WwnB18oNbsaFK3k5AELqbPcopRvKOzVWuZooZlbal/Ks8qNhdkmSLvBvD1PoHNXqG27pULiCiJdswnfKb+FCn+DgwpY09aRecL5u9Qzfm3bMG3SfVSP+SA6h/4bfQDX6s2I3BXbDO3Ae5Dc9YoLmKtv41iMXBl10le4J5bjkqW/Tnz5OMIo5aSf60Fo/UbYH/RAO0c9zXutdb8B8YANpnmcdZmm/9ch8G/fAsd9JudkA5epUgLwtoC7eoxfBNhGlX65Ov2AbCGMJcG8GwZMkG0Rw5wS9t23HkSdoql6h2FhiMLSE4RdWsKY9xP0LVX88xr9u5gIkh6b2DsWwYHB23vQbrxsvxVIW5+rddZ0vt8XzYUCnNEjM3zH5A6xOYHFfONsSogV81Q6t5MZEIPA3Dkmw9IILyuomr6L4gxnpRI/wpHPljOyM5r63iUkEJC5iJ3qjqpVQBvb/ThnpcUNw38QQetngAAe4r8WQBLJbf5gfPlc/1x8IoJjcS6gvv+pwk6Dd3JedW6u4xJ2hLHFiv1z6cdtPnzCXZMVQ6IHWmX0k7Kb/MY/Yqi9J/yqg/tL8oiAuCymWwgASmNVewYaUZrHBMbEb6/bDPm05rIC+CpbDeelrw2kCrYZxdMkCQqKPhSgTp6Mry5rVu3+NamFyhaNtpcIrWwfji2f24CszGCI9k912AjGE/pVzZbLF5qffR5rRXjjxV5sB5vMVxRe3PBNs7yKUeFY8KER3jZ7t6bs/UQlxaMEYDt3su3aAHUAA9imRr16Ol20e0lmnieiCeKfL+AopYPzmxgySBmhwOTpz7k5EKsE6+BRcK372LmLz1tBwCVcxt72cQLxIxXcZK3I2KJkaOgJ01WuDe8S3KlIQu3s4wdvh8TVoyI6H00wD7b3M2CZgHkUvKI402WgGJXSTZfAorutw8xX1Q3f3PLGR00wf/GtC0K2T3dSK3S2j0IQ89Lw5QA4j52NPAyIE+AYiimunHlyTiBi9HqlvOigEZ71bNw2rWzwHR6GUm77bTOAokW97FeGnUKxcdSALmObUihU6xELGL6JCF1+FQ6+Jpk0eNdNPF1Cuh1xVD73iK6uIxvxoTxo2g+DS/m+1UFqJQQ73MfT2V27Lp4g4KieMnbb0gjC3sB/o16wDMya4yS9cnzBybT16v+Z4PL7ANj44Qcj7oRzJU74UrnZskbh0Xq9D2PNNVS9QGyXq0yiioWrNr+6t4uJ0/sUcjrTCmZapX8Ba7kX/Rd3FCkx1kQ1O9Iz5jmf47JLYCXgDzUkDjUUua9Q3gxn8iBwT1i9udTFbugnRJqBhfhngl3rmV1L/7JdUM4weubLP+QkHg5vAAR5hqtdXreEAam4zz2spSudX5VlSQY+5GQ5ztFVpv3DU0vJKfdWqq9ULVLIKcDXoTiIgE6os/Szao//kLYo1IN8XUK0Y4jo4x6c4DL0cKBWgM5/FhzkDj7CuCtrQaH6HrSz4RDBRhq0lkzsFl+472k6jlqfBdPrNh0bq3NcaMJjNsun+hM3E8LEngw8OD6gvE2j/4EJ9tOkm9nayt5falQ+FKlcAiDK2/BNagVBAF4FkxBx4P/yjzaC4h1NPwVX+6GO002/BaEcsjJWMBsjxN+yFow72H6NeECeq6ahVhYbBrZByTC1Y4D9uzxSQ5o9HCD+nwvG2t9I9oMgItNvF85Y5x0vo8L/YPzEW6F4ARUlLQLXG+dTsfPLaGq5cl7RFsjtTBt5/JRgmJBV/sUDppvUe1aDuN5/nuG3VnfpBeF4yuT7deEi0kNcyE+UC+dxJ7OQ7Vp0yIwRMhIFGZA7vIGA/Nt3i/8wOudB0F127bgXtkO2bN25H0poiEVwpgI/wRF4JUSM8n8qASa92+ycnt/eqQ1ZG0mplmR51vNRRXDjheNz9NFA1npTGhtxdia0XAfU1nRTpLmrbZ+PG3S9uIsdhXKs7OIJnFpH2+SvBdYrtgdA2qxXfgV0+OmMBA4zKV03hpPiAsDBZLr1jE/bfqzswKF3pEUvl9DGlUTI4hWtSE3PNrfmvSMGFVh0bMEdcnb5VV9Y6VLvrkYtWO6G4RrfZKtMxSx4h12vaW6n9hqvDhsaxQJNiqq6B4spmW9gM1/zisSjnw7R3OyLK5AkXWSsVRF/mM7GDbj/7poNucU8qcwYeIUae7wPSkUCcWVCnj2OsuwbP7RY+kd0py6yJ3JvzDXOMTyT4R3/cik7Qjm9NP+f0kPk6rnI8e24VF4jQL3CPcAvNY6LP6pDgm5qQzwX9NbbksZyE/zu4Ha/C2hMJWycnElblmTHx0WGE/xWYQoPFPchRFAFgU+PS/Cs0jhrT/Yx8ldEVHoHohQ+JCeUfM/BJ+OdqZgRn2qMGKmPzxu9y681AyYXMYjPpmMhw437jUodmXrxEi7XTNpByWT8wysLkUVNugcM3Ml1BOfDJJ0rJrwGBNovbKRMK9nU4WfQNAEoBolu1aYirhvsc/LzA+9D4ozeWOx8ote4HMQhuHm2XMht/0RrTFFEo/wcDeRKZ+780nJiD0TGfK707E9Idcq2LvnaidmdmWC5/FrDWA+hh/8g9uVcHI+LAJD1Xa4ShGYGg1S+DB8H++dNcqZ9SC0h8U/ESAXsAYChs61j2xTyZsU3tRTCo0WHloPuRw/3MCmAbwl4uTmxYLLVwqQXERCZQWtG8/fQV/01N61uXV3Cs9p37u492YZ/txS5dDObGADGhyWplGrNoqYvyATC7/Y3FYozpwIXgkWSdq3SIfNpD8bMC0X0kIBd2DW0TnHntFGbbI4R4ePw1//7X4QFrYF3HXZtLhVs3dZRdy87IJac49ASwz1L2SFtXZo+ydOVPOxp2VMiJb7K9s9LwIBhK2z/ZSMWwm05kGdogD6vV7KpIgPTCzPNjnvHyCLV8Gr1nlWKMmC/OFP70skRtfhPiKhx0BJ7/CPBNKO14Wsu4pLjHWmBRqWjitgj5N1DkLTEYPzrE3chgmUyQn1ZOmvf7ERobhmC2QqcSdMY6js3eQAL594FhrdtkL6GVWEW1O33oHU/7v42bWKgi+tK9GK+16sB5bZsiuWPRbfOD44UlBM3tKHw4eX+Ng7k51lUMpM/J6MprSmiTil+udPxuz78n+Y2citS0Ji9CAtgJcFskckK409+hK74ew0YUZLL3hiOh6EvLxPMGLG5nQ4eBhpaWVa7FBj8agwdO19ende6iEW4GHp0uTtEVSn9Y/AA7csEk+giT9U0k8MAYJa3P2clwnD7uizhSra2mQaVkixJp9lhV3W9ViLxpNxeyw/fQ9E4qRjUgXI7gBALJ5hrOX9M4wcy2+M8UB4w1mmDJ6LrYBAkH2VtK1/wE435nB2+63nK5hP4YUA8gNNtepJNlzei7z28E03nR4Hf/9NTYPMbGx0mwgn2dGAdqAQrhk2hER4cv/3zDVCo/60zEtoJT/oHkX5EQ1CzOqOVDdc+o9rosEjI6G86pBakI3TvqSg0wDNPlND/Hvd4KECv0vX9VRbPO+RxC7ghc2Ufqp0XPp0p+aUncP36fQTDtr9WdFaqOEUOKcmIGBhjmrOESwc6K77H0Zoctjn1JLNk4EU6D2C90dHeJSZkA73pgg1xghs7HDIGAE5qa/dGEfREKjNVKoR+prTkpStVEqYeq1RwMKSB2kk+a7dY00FDxatuuVBz6o1YyFHTIqMyczY83D/GwYt9MJXjJVuQ+p/fhEh2B9AZhwZin1KDo9OUl/ChUNrRfDmIF6VsSLV9kY4+rCThFmNynP0xfGq1jCk5Yl8yfxxea8cr2TyiF9jVI0VotC+UYqVrEhymGqZdEfqWKj7TpRjgDpxfx4piD8LYoA19KxIYOl6H3qQ/kblPHgh2bFKehBrzNDBts5NfADB1KvCVI0q3ZflSyzqhyfqsjkuL4mk4sWTxitE/eAIwBdlgoHVWGdx9vz/Apx9loueMB4/XAJmIPGnhLhSmRgKDPnCgH43c9q82D3o/TEVCoTY8w/oY/o6MpH6q8I+GLGHA+/adDoA60soO1akoHR5DqjCpsohjgDJbPyDUDnGlsr8AkHyFIllO2evx6FScL4hkovbYi5w7Bqv93bXVXaXphmw7u83jIz+Zinrm8o+GvkxY3jR/lZ36TX4Z+58eE4ghMjw6XhHfS/nFbUhZvhhwfDTBikXZ91TcaNbKEx86bP3bMQn09cM7LpzzM9tnfgtBwcL89iKsRu7krT/MULmnvRVBPGAWWujFVYO7Dqq+ZhOcnpybQnyapuVJhGeUcNOpWtaqz5HWdDeZL6KIDARz7IHaXWiEOSAK98AY7sGgeu5OwxmD1y/Qto188UxL/O6JiizAaXfgReaIaAU56PJf4+OxT2JAQnCSH1XUxXIlcnRW1ECKtEHlltSJHu8x95jMoNW9LkvTZGGs2o1Z0VI2awyJ7TnR6fwro0yyNNIdyczWNo7/2j3wkL+eCJFdNVvUVgHd0b7p7ww5sWoXt9OeCy1Adg2Lpxu1OnJg82t7tNnYe49K2twBL6s3EKo939GzM5tc9qLci9CGcl4bCXEspzHtIZETX7H4sNuA5dEBGANG4oZ1ncvevkf6m0/JuPvWq3sGOgCR/QGPAbhKSBnJrtxdaYdLwmZEDxYsQZiviM5mYEt2B8rHlkWXn9y1P6vLuw6PiynGGwjC/iqxbNYzwnokidd0Y0pGbfGcT4nCBeSxRngwkDc7RYY2ESIORi6Czuv+iddJVKaUL3evtpmkcM1ZGtVj/tFmjhYuJdoQlvQtXCR63zeFerEOjkkH1QCh2PZE/kMPyu5Kd0EBYzNiSasZ2DdhvCyBnlRjUPfAEKjKnxQFPWNPMF2tvDWT9dJZqD2pCUQYOYmLy9JhbUZfZUzC0c7k8xHlEknS3Bn17qQlrhXgLFYOdSUZ1eiTe+xe0yiUQkKms+m97AgfOAEqkvFKQnNXP/zUF4B5aiBuCA8epUyZ7SnUWbIKaQ/RDoyR8V1UXmtpIix5AHFk8hQisq8GnhQMozVO+ejLtSMi3l9uVP9Vhzy8z/S61KwpAGDTlCM3jQ3hxS80utt1Wm6nu9TeNHSj7xJJosuMSsU3oVXaIoWe7Yw1SZ0199lFGs0pWQXrC5qqbBxHrc6fx4uyr8wdme4EPmrAGGdxbjUPB1YcM6VmeL5XKhVtH0lmnFS4gQgnoI9u64ZN5uNO3c9u8hCkSHHYewcg4mO/y7MI05zv3B4JkaayvqHsmXj2rlAxqY76HANIGpSIfIHgje5Rmc975iRhsS8Noama2OhMZJwu05nHQuRnHOEbus+FAsNguybapRjaSGQwRR1FdaB+ZDyepplnifnRFQEGJxpGM2vOqoxEibd5j7NKnDPFtLe6N/AJgxcWUmcRX2SUS8KnaD/KK2IlN21Ce/lAOgvpepEnzqS0P3At7uZ+QOJCgpauWWDqi+ZuO2zdRbHmaqkvf3nfARUEvDFw0LoWhdwkwJvK4BzkXT3N2GwyIcewwZHbZ8B9IbJcRJV8ZGxjrGrfP97fOleqa7JtjdRgkBTPZiWBn1BcYm8eiyL96KwSh/tk0CJ+w/6W9vQn/eDHJiI+CP1xym05q1mEYCrl6WuHA+8TiLEFumrUX7rJRVL9o/O1t3ILJQ1TPNdHfrvD7akvK9p/jytsgrmrgR0KOhbT3mkxI9DTC4kdiMxzPWw2Yfeu/4hZYP+j+/8vN3WSi5qYVpqhKg5f+GDj99pjTLgcOybQC3vSLNeLfG/TXVxqKa3MYcycm9tssb+0YvWmm+PLKsT2am/pZe4/VqdLwIt93xdtlgUjHFemlpedMIuYl8aOAe5GZkAldmWBUVlbVwdy0IVehp9THG928tStVMUDyAOae/foculqVE7eknI2s0sPZn/Yvm96DGY1oSao78AHpBRlzP/YFvbJHCBkktMz3tNqdWFdsBvQa+sXm8RnRMfcip0iwcO1MkAjJLVkVWIT9ePtM0QUZyqkW02zx1vPQLbRCKRTY0bowIt58h1JalSvMH0E/qWVtUWx0mEwgPEUwa/brw10BRKSRpipCP3N5xzxn6Sk8o1CqYT83bCt1HvBB282w5F1no3WUMF6Sspd2WpBfcPA+CBf9dhX1B5twq3t1Wnelpr/CiMFSotTuMR9TOsknRaXWKZ8uLBseKJpNVIGSooLMSKy8ynhOdfrMVu9Vgk5BF1vuk108hOl/1uq478kBIpoiV74zUQWPxSrYauzRiuiiQB0ud4J1nQIii14bOyU1d1aRsDb0PF3gjfK+D50NIH/eWMzQz7kaN//hRsrDWTsh9ja2K9ju6sjNGb/3LgdjCXRqEGHDZOkNqUls9ukZKL5MnxDgfaVqk0HWZKoFeY0I16CvT5K53pTGasTR0U/gRK9opln5D3q7/29Hd/pAHhDP6kUBgztXTlrB2CN7x84SHYX5GpPFk7x0/AbhhOOubvDvSgItrPU3ZjyQpVygclKaGJH1Q4TutMp3doKf9Ao/As4Y3Ke0erGKykvygXjHpc15AMs+Bob3w/G9MS2rROH5DGZp6sBGFRgWBsOuUIYFAaqMouObtza1TLo6xmCFxULhXkIYGsAFoP9YRrC51UX3zCg0aLT6g2lLdWEn0AStSxMlOo9cucfTY8GkgRWE9wkDoCp0iK6DyIUix6VHWnQwB+tHChXNgvosEqX/SmY728IUUgHuZn7t5Li+BvnMz3qcvlgJnR0exYa8KCivg3ee2INlVSmkl+Tzr9DrRlv4UO4+eSKsPhKd9qh1CWGLWZdXH9kufi4nnCDa06Hev2e1Qhx203HGWcx3hHViAVNfwG2ScRgbDxvoaTyB+B9Xa1zCWX/hOjlQEbhDqMwUNZfnuTzoWUUTwDmscy8vjS/WZcZwcgeVj8sVALHIKiAMZv+X2ovchjAQBBtNFuWYbwKydPXi8RJlDElbIXf1Dcg+khT7Rh2vVVZe9CCqPKSIE9Da3R131as59gJDkgxFUYNWPG3dpnTxZPoWGw1X/h9Oq5qY4DXtjQ8UVmQhWp2A5ivvg6kUOQ92nfe8FRGvhL3dJPq/kr/rYuQ/sLs09i5eD1bD+KceGfVqlCGLc8Vyy+QDfcBV5uwx663H43paFoQ/lK/7x5tsrqToBXcarZa89ItRNZ8cxVrrm11lNqf2v1Yck0zvz1NCUYxLLaSbLvSWSNJQ5CZWDMakoSW+u+b0Yg3e2yxlU0zj4h1UtS0dXvQWiQ1h8yLRAwuoJBFNVxc2ut9agEG3gGMJMuKe8PjrMZjzheXbT3kwTALPqf5HYkzLrVDgQsMlBUHNRnK/pLYWyNYpWYXRw94TGb0LN5m3gxpdiV0NeAh8EKHCtDKXaxKplHtovZWRaIuB5btCgrG8fdqIca8LGqdhNELjDZS3TF52LKyjWFq8HlAvhg3QxUJ0TPW22EO8Ycob3r3rXrCbj5u7iN+fhoDgBOsYA5FHmQoMEeiVrn4u9LueRKdS9mb/LDxk2vPKxcPxaxFcozc0XZ2T8ft82YNMa4Uq04aF/L9htlR9eQmleIGkIYzl82v1NHnAqbm3macqPp9JYAVtKjfsyVFKmRNerqZoWDJP72mLf6MEDNWPsMhoxu4rFSju5surlCymHkz2qEZkQDF8YflUsoIzsSGpkni1a++2XiiHgtGqR9K6iEwmC5uEUaBh++vlUo8+70ubV4iS9EakWp11QU4x6Tyu2iNQ2ubswdqsvnhTpbIqx5bXqyaO8woM8lhDJdUh6hUmlNKhCQmTEG3rp78VVcF84NrdiQdr2aWQcgw4jBuyRuLk032L/NdDJBwyhiVw3riKBMWtw5eQHB8gR4zp3wfw751ipeNm/ys2YQMciZzeKN5L3PdZoazNm7rYBojPzTcno4Ewvv1TqmaEIZHWzEFyVm2XV7zBEaQZmn6iFY1RJWktBBWL4oIyoKtUHim7LXgCcgkeHo4j3+qu5waZFdWw/3xLH1+UBcTkdAhKK42jramK/BKkY4GN/3Av30MwV5vd4aBFUFgYDBUSOi4bPUVFVTckrSbg+7z1Idm6TYBBjjqlFTgVudK1/A5ScbXB/xwrwbIePnnFbjUpFeNlp9k9s4v5JccVGBnvVu4S8b+t6BYgNKDfPp3Ifd0NManzGksWHT8e3WHcSi5RWP5Uc5V1KB6NE0bxf4M+bGOsYLeVq5DOmTt/8KJjrZVxWZ5WFqvmT+pZOvub3a91a3RIE6DsCfskiT7caKGLRNABMnVYykTnKGBBLAyUscXoEEbnlxJVDodIN+dECuKt8x0HkEU/SNvhn+Z0ZTJMZKp8uzwF8OMsHznGDkuVRk/vfdJRwbwTlYLgtSO5EoTirYW0ZP5VlbTctwv/oKdblOdDXHWHSt1kJN/JzygdYRwUyDU4f7AvJd0ZTSnPiJ4vxRagA3qnYWlC52U+hPjoVCFkPwqZVkwlNBP73Qz9UT4DLn3YhuMf4f7ncQZb0xmTJrkdxu1Wo21l1Wjl43nkFJ8W0vBNE5/h8e5bdL3eoX5TPsjorbJmqWOYtkvyfHq5luDLp6v15powLa2pwmMJU1LyScRqNr3XmS+XmRXq+LPuj9pe7HasDOIglr+x8CgecMNnOhPm2ix1WU/kPq0Hsvf7UCOuvyPme/r2bzgaen4iLguwlJdTFwqMFLTsb2TOVDRznhG84TyRj+7FAUflEAc6BKXBBiHklM/b1NhLTKDDzIw7XFUCdpL9lIBCAx+ktWwt12IHPj6TnSgaT4EuJpl+2BGwjXwj8X3pF10g7YeX1KK5wyOaveIB6m/L/yszQH4E9P8aqDZ4LsweU1XTaGRYRkQ6bbAwdU8Aj6cuT4Wv2yLgEbLpT96TqjXJXzfPpvMUyctVGI/WaAVxn8OVs8Q8ys4O7seLaacoHq2H7kzeSlSsrsrXRB/p5OmxVfGj6jqU8evBHIxYscjDb6fNPsvc3EZ9bDyp1ZQkT4qEHkcCc3QPg1NTK1Pnn0PL645Zkc3isX4gd834trHHBS9NK4VIwnyjeA6UYcZVrI3chVqFgZh60337trMaXARUtB2oqa7tCSVigpnDpBSxxlSGURyhWJNhikV3mBPQyeFgrnqzjNDXpw4aBMHhthCTxwl/DEGBjEH/n/vXSCR3zctfl0uAh+7N9HdQmbHYkBKZzpl7/RXxzeqF9CU13MxspSS27aZZ5stfx9iIKZr0d/vxDB4dfS47lWwogF4A9rS5gZKzznAjB+Vecb+6s1ZaGG0mHwlutK+kMD5ceByRX8htBRE6SyIKc2wLcXALgpFY0gNd84yqK/tpXm7MSZtvdteiu/yu7KsobdIGlkL4rWYl8CONQxd2moakEQMiS0W9v1e9DXkq0cVtMMxHXnrFe3f58MX2/G6syR42jwOiQEIf9HdmwV+p0YRBbtVZ1DLIf/gqWawh4XW2sx0ltb+i4LhKswMxuViSdVSs3cEOgkRYlJFWCd7BSzZSQDLsHzD9Mt9WN3Ie9wgfrJVCfxXEfVYZh64mSF96QmHyZJOKl/VfD3BTeM9yVBVxzoFo9YryJurwG94RAOhwSI7mWrh15DHWsPoiHzvyPUIGEJrzMDcHwatecxb2S1fKK20P83KERRCdpFpTTkx+7JElVzavvdUrDjeuYLWCwb0+nbCqvgRNJTA3UAsuimSHBNqb0RilKZKrqeKaY2WrAn1OsZQFNieS92Q+pTkPxJU7Usu8FIs1EbENWSmt7JqbD12yF72W+ytNNxduMtmNjxjuWiBcg4LOOdzZZ2faiSe0h8pGkhuJoWYLRWdX6rtvPNcenYbnft5HS0wqQLxWExPUIcy4OZv3mR/yOffAPD4QijuonA8qBl61GO/rIUN4VEqyDG3v/FNaWN+IaJ+T8MPlGPv+pWcUB9xn5yumS6mXZBBXnVRg/dSz5JKB8GUJ18FHZcAnLB1KQaeXtP2DbllzQ25ZTPa15s5Vny8RJtK3bllNFvxHxM/UiEaNM+SO3LSQ4qE94dPvleBTK6jqmLiTS5ByZSaJDrMXwHqdxGwv5FVqJq98k3IJ/wHpPkebWnSNH/u0367aIBHyaFR0em0cD2LPj8CJ8QVH+PH9XWEO/OL6eG9c1VdxZf7V/Stemx/bYWqN/gPaqin3kEYuH3Ti8MvGhe4phRz4AZm86OwxzUQjyREVnDP4aNSDkqIjDFu6A0bD9ddnZGHD7ZJc3WIOFHhSlvyftrbTDnhfYxnJeLiOESZxk1CEWXODPNuD6elj61rzaGCcNDBnJnkPlzqt1OOCELi4WXcYlY3b4+uvZazXAry3k80cV/iUYAA72jUgW0PAQ19IFmbe/queXOVpmXJ24OZfsWzibRtWX1r1UzanpmRrFlWU7dcchbk9txeTCXHAumwcoPQW7nYpLlQIr9TzvHWGwoPyliFr/gghtqLr970mJ0GIrXS9n3HaV598XXwquvO/ll2L44RPWYUZBwyuQkZnxbc1KMySb0paBIdAZJiQRBcHMvy9vS2NmugUm3FCA/Vhu+MhGTT9Je9ygVJ0hSDRmrlbCa+zS+cs95U/hlbx8wTsOkfrKrK192nCiF5yG3Cy0YX1a/QiDcaL/WiqDPxh/rcL9RDF+ThPCF7MY4gtVOPd6CRudXV86M/6D7E0Pt98rjVAK7YKATrfcjTtGWSGVyVmmDPECXdTDCuCipF/2xhgOl8Iqvau9btf6DYtWbGuXOyQxJnYbhRmEl4vRwNeBp5uoZzeavBbbXtVKWiwHXLGSpkH1UigXSJdWrX7JMofqeuc/rqdXKfrdy/dQp428ZxupOm4jW+lPpcQ5rA/AjZ773b9aboqB3iVpwG7optPFsJeY/xKLu4i6j7VRVkNAzQ5fxkRoWMm9w5lOyEwNhXc/pqzPQd1jr8jtjSTymFJ7xCT/BvB/guoFVisqMydh7lvy2i64ExX2vVAR7HTOhtzFOkNqq43a/TL8A75MGRQX6AhqhSDwfFbW3hMlr7NJli1Tw/m96Ax4cH/dJjF0AX4b8UvEW+4EFYVGlIcwIlze5hHr71KGz3oV0Y2305YzWvTI0ZrisXYBLKSmI0NMJFdPCwGLtCcAVb0ZJwoA2M31DvYNgbjQ/qMvmHWqFcUPGSa2BcSdi6x83BnolD3yGQtK9HN1kPXy7ysvu+9kAoWzbV/5EwrWfUkvndk322rnSjn1geqVb2hcf8zk2RHuhLUEBI4MUalc6PNEdzw9/pVrR0lmtGsX0SpsifJqNOUrkjPG4QnFfZ8tycIpzq9fFdGjtJrQo6dYUGeRlTmmsXyTCcjRZIze9PCD5U57l1tfocmxYs8Th3LnjnmyYpVgesOdxiCiZ0BLoxJHcczLM3KZktwgAHNfmJUBLbTYqET4Obt511wEWdOd+x5LIQ1cUMqlDqhsPIhwFfKSqllk/1F61X1+UVvFOTSWrsnk/cgxvzAsYZ0QUvRKmTWcblE7jFB9ZsAAvpUk6QXqyCWODrbcD1QoecDqMssHkm7Mde9jRaRjm1F2y8FSJ4f3LQedquP1tVAij766hF8WY+wxy5wgyGQk4kFc75aWfbkwlyCedGNa9EpDyCMOMDOx64oHpPkWaA3Rt28ULMpYtsffP1/T36HosY5NJrafLMM54gUp44kcx3VTOKH1DjZay1HPfWNWEOu5yMByusQwlY/sHY5+UXtpkYvCut/jW507DYnhSZ53m1qDiDQ2MtRTi51Y5SB5ieWhIyKZWfBokiGhASDkZ9ZjnaoEZ5bDHiEJDZo3uZqKouqUxBeDlIhrY0yHKurVBnl0T1hnCzkqiNSkij4VBwTUvIMNItZrO3P0JqgzTj7JOwJA/p7kzODUT9EIvcLUAAVtX+pKc16v1rh8FEsb6u4WXxAY051uzir67ITkh7aolMUTOPWnZeu40BPMBiINjLbUxempmFr8bjxENusafqUMLSl87LS/sBz3R7zHefzX6Q0yFjwYvMyy/Q29unTV5I9HMHMKGfC6CKiAqTSTYP2fCN5/BCtaNc/iWgXfJHdKUrlv5rdZWtFvYytTGRXIGANyusQpravhU4ZEFNGprXpuFUMMI4u0EneQMxOYk7EoTHbghrXTAouVT4/VdJS/YH/kq+6qX18pE5wS9dc0qGJHiGwPuFRN3STZw02FKelsZ7V1YkPTvGkkgrDEKpgZCHu90cRpExtcMf5XOomLNrAQWPt6kU+QXgOBOtzrvCR72M5Y25pzVyQtgAAgS0m9am3pugwdkDgYTjniBTXomd8im8WSNeDGCfNbicrSfFwg2TcOKwfwIh7Ns3DJQ8tsKZ+O6/yoMZMKN1D9cFvCKrZPSdS3UODsvzZ8dBfRirpLlLwO7oOud01NpV4fGwbiKFxAiNCgUHUqG9nTcpDvqhToRahq4n3rLTGgtBMeFzG+yAYEXvE2LnQ+uyqBT9+QcIxWoR7bXr+RxYjM/hOWcn9bYtDirUsLbc3qO8y5FSfaIWv1Z6DZhGTfyZcbULm+iwBTujL0Zok96h0+57ubrm2bwHgvFFZhRoJcAgKDIjkwVhbf4OZwnxG2VHEQnnQ4JzP0YHEOa11wPVFbApRmbZLcpPmUqZoOlzdgVwIzGQPM3DGrO/g1oN12bnKv1IpChXt+/ofYMwddIkL9Z0nqvq2OA0C0BwlAu7WWcSScwyIXjPLoCbCQCYfkeSD3P1sbBREWv3LaeDEM3O7N5pi/KP7NJdFMC41Ku94g7ao0TAQnyILr5mUj1tWfsZqEJ4JdPo6aDk+quBBuuXSM3r+5HdRi41qoZnN7JE8KpMZRbzW+g9loGEaoFSNSWOd9d6y36Uvswovcs/c+ib1HecI0+haDsdmmorr07kCgl35XR7LENgA4bR5AcLfvBMbjfBLYRI2GaR4lo+Cnq1J7dAQnJ5J1kzix1sZy6vBpo0H5PZDEzZo2sSrHdgVAx0Nktg3Kf6oYIZnyvxlq7UX2+AEXWmWdMyZs5uFcaANq+Zj0sxecJIW38zedEX6c4/DO7We1tPnfhk4fLELkbH3961O6yPhJfOnVla0Uv2GkmGNrlb6nKxrrjs/65xfEGDlyxinq413lDqCXiy7BKY7vYxNQk+EkgmVjGNoDl9JZvmi3NmhS19Tpa6owtKJX5IBqd6sdGSUa3D7EwhNveDawR9EyDeUcYX2ggZAsDLsCIIZJ0zRkIKI10AN1LqC+n7E6c8/enEgbuWJPTeY/wHSGOCgz1HRkXEUrwGoXBZ1xpRmAq78nbW8Xs0/8uX4OOE75+9x8rSJHsWU8OxqE8cJM9R9xYVS77/sMDVOLvzrLwOuBjLGY9Z8dTnSovdrP7m4KWgbP8F2Cu7ASCTmAOc1Csbbbuwr8Du2NRD0sIRCOiEYj0bJI4HWIHaZiBui3ceK8HfDZvtZXM5gNaPlZcTSeUJIIh70BwTY0Jo/tH3j5TaAQwHInd9NKMIVRLvKVygDkpxJm9aPaufpXc20qzfgpCGY2BqTW0ipe//5EA83d7CVIreAFTYzgUc9+1yjOHXPtkvO0frvThb7rnro81/KbxnXosF5RJSS6mkfGK+d4Do2qTwYmh3VviRwEZQijuoZmOgVvrmYnxoY/lB/aIG6hesoO6GLVwir1UMU5AGKMfWjGL2ZZ4WMBR7YS2mBjgolwqd9gFpCF5/hpVXKWk+hpVHarO9nJ1CARGVCD18XqRmbSKiCioe+3Pl9XuMlp95pBD3C/XQspvNnLNt0Sa99DXPN+nQq6rs2b/eb0fFU3O5HACjoFQ/VB/5Vj9876BP+eeRuU/4LuQ/1nwsQnsyvnKFv3tgFma5WKh1GTladjhe++zT9SFysbUJfBt9CmwguEhAHXpG/mJH+fWzLVevMIdAA8OykZanWJ8r1JFL6rVLuxQj4owvNehmCr80bi4DW66DHUMmtmusqvP8POT8cJZXPOXyHS1TJDTitSLFJoNOFT3twm2TYoVjSgOWmxS4HI0unvYDk4F5pAFsNrC9LzX2ZrUCQRM2K3w8pqkN0JeZV69zrq1wEQhsZngOVrFty/fvlyxGBZdowTGKYWtudcY6NGG3bL58jzYRuLs+AAAKMEf3yRHyxA0sfLI4xfjIVOXxROS1vadi2y7b2jtmLKc9OC4dq+6cn5p2wM282zN9slH/LqOyUFJcQXrtCsbc1MtSZrEiLQO+L1XPPDbJpbI7z60sOXDEhHm1vaxsc8q/qwjqHkZ6HyBn0TRwlArD1f2HSMbTfXBhAKRWNA+r86NAj8dPu55bdj8IjEuFq11zZ7phftEweEFP9wDmvKL0rCBawNbOO5RhYH8dVUHkr6P1wmt6Pz0nBEQ5Xve11bgAYNyPRdh/Ht0MtQ/4KYGAB+uJHp/Bsep8uCeUs9iPSOtCL7ssYmIiU7MVTTPnGXb20T4dSp2CavSsi3DBph/DKAwz1YuRTBl6rPBdrYp8KYiJ5XrJoHojmkYTNjAPcW/Q3H2o+n3X3kMslnVRrTAPrOAPctWfp2cCMo5OmnsYY7v7/ScowtSIe1olAQ3wJ5QVU/vBwVTWWgTKSZgTfAKkgH0VXfvaqaInggsVLwz5LIRaYfzYCFJAtyeQQuIvrw9aRVR3PYsOeIV7cuRorGwIXfT3eNo/cyqRzdQi14XOKiOyEkr+L2zK1uBLqPShYY7pTVVbZ8SI+/stxcoWojAVn0NAIC3ie3U5O+j5MaUGqwGK1CjEsGibDW90jl95MeD4MVB1R8tBIVy4MtUHBlvSMgm6F3L/I51QglJIlxNEcdZ1Obj20CkPZTB5nMMr4BEbdlix9IsuChOCr6YQPxkmiYEtVy9nDrS6wjpcb3cIWcW06GVnPF5rLoFX+WxW7XMe2HdV8KwsG9ddO1wZ1IjVN3ifZwLLGvzDOtVwOiT3vt9u2IsxveeAKK4+xugNLNpRh/TSXYmS5zWnKulIplyamF2uZT4yZRmjcJMZYC2TfR/VIT1nvCoqMQtU0GWbnEhcuLN8dAlhQl3aPwPVdIfC3dQygb2SalCkcqsQyB95M2aRSCIR8G/I5YT3Z08omldqcjW3jWpRP9daaAIdMSBWuHObfsTUnfILSXkMNaqEea6Rpc1POm1TohB6Ts+xRwTTE37GoZW1nnlgNSXflsKwOIh5hyMbM+DCBkZd3j/KdvVHZSh0cOhvoU/d7fb+aj6EXoxH+XZZExXABRSQOZh+fySufhdYWzdzkN1vUtwTU7+rkH5wzHx8t6FycUI7UB92i6AifzxRhIiorX0378kxwdHTKBFFSDDMvq+e0SKYEvCLZqkPmblfbzHYHAAQxH36v9LPvJPzbOZBccx6VbZT1ASYJzqao2X5aAD2EIenO/Yv/tuGcLzd9713NJ0/a7OXt/Ah3ygOENzU3si0YlifV/Qy5lx4Kc9EdamIkcn625p72G3/xKJ9LRNB0XertVFbb8BWMzIrFd1wK1fsi7SEZsaPsYyEjlw2OIApt++mEcMbixrI2en1ZqgdoqTtRMEi5mIyk6vw1F4sQ92g5ELPCUBpYNIqzSg2AGm1O6HlXV/+TWw8AZ7Lit4G/uqSHVE9hgoAj+YOXcAZPlRFHmXJtlHTdl9THN9I3GZacSXgIXELaq+AGApKISMA684dCEHZdzGS5hh5c4Pg4tOMjdmI6S5ooYY4Yt/yyk2loIYsIfYMwKmSk/x5mBTlhMlQenSguOqd9umZ9uNA1Hdmko3ohKn1MFwVGHID3OQGCFuvY+4PQJC1XahPz1Gka4jm2Lm0Pumar3q9DFHoL3iZLBcGOJfUrUVmRqoQqWwyZQCdBCO0UnlelEZ+tgdEIRYO9IjvbLODZltF+dOLCcYfwt2fFi494AppoZ405o9j6qaWVZgm7MGURrmj89pURflQeHPxuJArTRdmWwRK+4vmVoK9QhNf31rqLuG3xH89C95l5uqdbhk0G+1BfgobTxuTUJkQjdhkxffRoqdYHgQ3iKeZmQ2FmLD1tAdLADaw2OHH0nEiNdDFx+dWk66LUJOzz6hLRwqM0hS4WtcLxpafXUwAhGMfxn1JQUtJDWmkct/cAUO0EzGVCoZVp/5WsolAc3aFjKtxxhSRoIMEEpIljKyVEPXQ6hzAECnNMxMZl6m5NAinSjmwLjWp2LuZjjgAkVwZmXRpQIX7MFWs7DRZ2Z+nESCFW8GRxAqfWYUu7h8i3ey8i3aoArsfDx1KNwmj1ucOqdoidY4pD3s9ITtCXUbvSIv6XoscuImcxjiEYov7cW3NFT8q+GjoLl/D/Fmn2Yb5rNq49BfQ6wUao/sdgKnoR2hXlrCiY4/nHQIhIsuiwCQ2mpmEeMJspi0T2AJ8pNHh3mEojfhjqLbMUE0uSOurUGhpZ2/YDqiLCdIEhk3mWnTY683brdoJOlML1qMkHAMzU3Ize4LXW/u2wCbix/2qOYnvuGPEY8yPXOAeQiBUTZUgWR3npptVVTAGj/Rc+GDUDoGlpzzJfNrMGnG8rxlFN7lPdtTcmnVlM44nvhEd5U+Bv12g8RawqQfVU3y+cqDpTJ/7HrtnFosIRM9wiuZMk2eyvyTm6m1NGkZmXdrYqU7IbDVmfDOYzConutdawTYHIXgV400DPm9aN9/3pWp2pkrFHeEdd3K+m60b+vkCwHupv4pdjo+WXyKvZ4zQtqCnIMhDAc2U10FDlLkIT2GBRlwzfvb0FwTu+WtS6Ybt4hlqpyeRb+uhKm4tviRVaYUq5CqVJuK9PGyxdNOvEpHGOGwbyv1F0crrkhSh/gdp2q3ppf+OgIptVy4WTX/m7R1xGuOk4HIYj4AG9w3clKOj609t3FQy+9nP6DGaE+qTbxxiDRdrMLcgSDM08BT3HWhTS7CHvJX08R1ULw3x7e9bXj/IuuhFkSmH+mnP9uR5XXoG6nccs2euFQ2FH7RtSVrUohE4Hr/iIi/zXM5ZUEqiL8KrhU2aQjHjCvckZO9ApYmOcDxz1S6P+Ksj3AhBVZ57kGgJJIEmYMZLfju+OHjLCUHsVUlqgWH2zXh019VZO/NVgawg9XfTD21yxK/oLJDGpsM77vjm4ffV4WYzAYFH2/QgvKBOXG+/RdxzlTsJUdhTESUJ4d6CJIY85cUzPsu/EiTYh8JmaKvioonp5cT4PKCJdIPcCJpPY7J5lZbq3laU+vqoL/hP6n8tDQvaaGFm05MDnCUHdOPuqwbCe1i/70ZGz5sz1pAX8UO3PMPNTuRaGVbaPKaMrCul9fMr+4asqvZYIS9hkrp9RdaPb0AsFsEejGSud0ki5rvD0CrhvxMqLktLgR5/Nx93dHGPLjpwuunGevBmPHYCGJqocv3MlU6tCA0Dlu1wu1HtJUeJLadjiwz5FGs8ahQI26HdwrnXvGyJOpeXZ9xnqLeGJ63UIXXjE+CslljE9HNBxY3Z8h7Hlcdjkyh/WH+bk3sebPZVaSnSYVX7fF+SHI/rO5brasBq4a00hl8S9d3NcWetRmb58JBwFVCt09Wrj6pc+7Poy4djw7uRaCGi93PnKRZf3f+njMnOP1Jo1M5JOqZB10o60XJDzP7M0euvs8WgV/iX+8UN93XD5M3Q13GAgiod8GeUG8BU2Ag6sqzy4GWTUdDDOhnpNX/0bvzL3cAJfQGV9WUaipLaQhlVEcRhBnefXGnu01ENOaJSf46bwwMUWVVXdcmaUgJVMfZ3B7Nq4vg+VuRK3IDDWC0lqOEZ6IAGy+bicJRrlUqjR7mRGiTqn8E8LPDfhRCtOoE1tGhhY2yXH7ZW7wod3FETqLpANZu1hMXHuItQlmN7gO/ZPPc6nj2Q3qiwe6/T/QOvAX9U9iTzPi12Ets8jBJu8gYHoBEHxIwJjU4pZXXIHe2FuOLru9GeN6P0l9xFr+ZU+Z1cyxBOZ7PHstMIuoYnIqXp85qL1K/c2zTAJlGwF8dmOIoRPcDJrWcS2bd4O7heBGzfmcdwFhjZYWjN/6II3nNf56ndXFGzW1TFB3wUTlDwGOVhS8c7nl8xwsoTZksEMd59G82LZlVpZrDF+PgFxAHP1N8t5PjURu8UBEpbT/v712rQI55OcHDaiHjjRUREgWNwfmJSzpaz3fkEvVhLouLqxlFGHHEnY9qIhgqCGModax2ivA+o5xfv31kCbhkzVYksQ+j8WCq6rKLZRC7fBArJ5GLI55CYYv4r/WMS/sHBFdiyfLTfQTCbVFK8z9XW8aDZ7m0CSl0QMiudIVCnO62M4zPUgqOltMFhvjljFZjr/+UTBjbQyyRaf0iH6GU7rCRbO/Z1OS2DonB3q1/fb42hRRbxmfOMfhRo5tJaU28CncPoWamdqGOKEseBuFDxodZ/Smqp09RzuP+y8LcZoTmrVqCfo82ziZM5s7AEt405m8RnnS+mJ+aNrA15GrChgLbp160ggGuwXoND8oclz44Adz6GCMUErIdxRTu0q5Ozj6/+uVLaU8G0X7fD+jrQjwM3FL//cLUYw65g4aS/MzS6A51bpIJrUGEK8xp10VR9xpiIyTjSNztiELtr2+iNJkqXUsNI9W2KlMlQR/Uc5Pwa0Ck36vno0jiHy2doMeum0Ym5PYJN1cRvUlHckRITB8EEkz4xFn10NwTAKr0iCmi+ASR1VSdehuRsusP5nCIvzA8YaAxWlIAN18qdgUjwOozYjIYYtJTQ++9GeDKbChZ+n/1l1NTHIt0OHg+uQ6uhXw2VYeZ3b4fMj66y2yQz/wIyJiv3vz4Vh3e9pqK4xiPXeq6dzv9vacbl5o73vzj1OYcBQUAOLk2spqKwoFUrLh6/lmMSQ0VHcr08GRrY+5D9LxBy3vp7nLniUVnczX6Ze4FJBQQ1PS/q3xpdEy7V6IFiG9UfNJkDR7zWbPooJgf9QCg/u4UA9Z90+iqhPC+VlKA=
[img-3]: data:image/png;base64,AAAAGGZ0eXBhdmlmAAAAAG1pZjFtaWFmAAAA0m1ldGEAAAAAAAAAIWhkbHIAAAAAAAAAAHBpY3QAAAAAAAAAAAAAAAAAAAAADnBpdG0AAAAAAAEAAAAeaWxvYwAAAABEAAABAAEAAAABAAAA8gAAFX0AAAAjaWluZgAAAAAAAQAAABVpbmZlAgAAAAABAABhdjAxAAAAAFZpcHJwAAAAOGlwY28AAAAUaXNwZQAAAAAAAAIxAAAAuQAAAAxhdjFDgT9AAAAAABBwaXhpAAAAAAMKCgoAAAAWaXBtYQAAAAAAAAABAAEDAYIDAAAVhW1kYXQSAAoJP+XjC4LwENBtMu0qZ0FWjdHLRn+/uA/kBBQCFQAAAAAAHHHHBBBFQACwB+IufXXVwDbwhezvYhC5w3SjAlYo6Q4x4+y1fi70x8toTjgbdr2nrRA8s6pbP/WhLBqoT1EWNoYvPLo9heGEISHNr1tmi9EWIzMhSVAhZgKfN2LydiZQbJftmRBz9CUisHx39UFAXDGfOOm49IH7aoAjDsUKkAVgIqZohW27XKrzczHAyjrub64z6CA/mH9MSuXNe3Pb+3PZsMsaGr9WyEnrJtGgd/8bG4VdnhJCAGz2JYWM0fNkabnXuUjpHAhho7D60SrA8GyUhHu5Kj7W2EdbP9ssvBq48ljCmvR0uJPNGiMQDmzkjFEAVH3IHu5/vRKipAeVGVSvGYrfhcE9PnxOVrnun34HVVat1ffh4XmTRJehOek67vfPX+J1qYgUtlZjctMeKqXv4mklG18NnuqPy+zvP8E0rHf3EuqL9R7vlRK8jbE+q5We5ulpPGw92Wrroq9SaOH4wS8awk2jc68u5LXg/KV5cK+5mMwrKialjELv+Zph7YLqi2xoE/wMzPpw+p3NSzCNppyaH9fkJeZrvaP3GFRqd56seS7/fO3c5fKGgwcK8ZEMt9racp7DlWyIMWmLnI2nbZ4bqBrrYbvcnGsJCZLxxK5FYikOVMIEhBVt7hmFkCcJvC7yQkr1DMXqOrQd172j/Gu+lwG0eWWwM/udaU8n8I4d/P8/zWpl5bSv8vSYqVo2udfRW3v8WeSeJixclVPLbb8lpl5ZYZHnaZqEvYieJYRZP9oDjWUy1BQV3IN4RHeakJeO8hhXjCrb+IOtMzwQxwbxrqKdFau1oA7Ko7gTN/Lmqmu5Ruzkdm6HnW9oWRX2UDsgBXI02ld6JnCblsJ5jOw0YwAgmx4W1gOx0vqCHgjvTz8w7hH2C1dODj8/ik5yvCutUMbGVJ0A6iQR8RDqVdP9KEXgmkm1qJ3Pl5JPtcBW7s6zPG3rMrfj79RUAO2Oecy8pCufhNjQRumqS0l7suhWAjofdP2Hwwx3rmNVM+iriGp/SfaLfOPZTqmllBp8U6cy3E0aC6aUcz+FfTaKTAYV3UQhaaK10+TKVbTh6kJhkvpAUSwbqHBZMNDyqp50Tk9y5uG0ohaY7kKofT0ay2e99vfEmrhxtCkBTXb8joFxrVqJtZ6u208d+nFknfbiCag7gqer2ctSy3q6uCpyquDrzeu2hIWcJicls3cBWwK67/FNJGViEP81W/03Y7VT1rnJOD8knU1LDg6xBZJ42DZPH84Q+V2C6efKX26YsQ+MP8suqshbg9GxbAvKRWMO+5CEyF2yo2FCqhCNSIJ6nIyL82x2f8xPT18IzpL+oydqCDNctgCjs8jZfejKb6wlL5L9GQCVULeZfan+CVVNOJef3FQi97BxYkNBXrP2uzeqr2m42TqaPUuErY8zKDEWt3VqnOqjjMV7DGJ0+Qeh/3PEUYHy8+yxBC/4WOZ5M2T/xcf/AAf1E9jMt9j8Bk/UIqh/1dIyhgpErLqQCiomdp083U9oGJrdbWZkBPRIrSsT/R5xFVuZ0OHWwPUMsEIFnbsBnMSpf4jt53HAt6bZNVz9mL9nSFWCc6ixrEri+C2FF3k0Jra1CTn1zV3aEzlgWYsvnX/UjwQEI3bDe45G+vfj8PaLQYZNj1zxHShyiQIRVnlGI50wEeyVXQKDaYFKPQ4bfZSuy5IGX1xc1Do1z0BgtG+GyymR9Lq41TtN1Bq3pRdD0RfA3I0tr2XF5VtrAwLXKLMdOlMXCTL50svFqj5oGA2jOCNqd+5/XIKXhf13qSj0dgESYsz2K/NUqAsy2TXI71ZfnvO7sOmceRkpwJKVgQCBhgi+4zN+y9Qvb0nhVhbyV4ohJNBkLtKVPZAkp6xWKnJNP0R5Aa9VYLLCL6/BohnaJH3RqJjDYnBnyOwTPjjiYoYQsCcHramfSBF9Z6ompZo9OcVbd1DDyqc2XVJQiHpFeIp8IwTmQvLE2TS6d3R5EGtv6kLKxlni7ws+QRGf5o9thIulctA0dryb7vZmOj1ZWX1fHK2h5z0MIqEa31DHBQxjgWiAruGOx/yCcnwcElD+gTnPtPNCkxVZEuE/ESj64dSgtubZ6fnwIlhanUU3tknZpZw/U6M1L2OCsaTfQ+LblnPqCjTgdsf/9X8nf6XxNpiIX+U2LfWvg1SzxecVaTc/JRYciOLx1PzmMTLmNAdoGF1jHdd701a4yawQWPef8psUwlPUW8jqw8xef05mkq1tkoL2E90dotTUVh2uAhzQz3TW+edvS9jmzVc9nLW69MjgoCThDSiFHH4Bz5v8Goui+6Y3wG0UJv7wr+SpInmk2Lbwph3Cis6jdHDB6qPs7GV2lXf9P7xjDtOB7JXn7hTVohA0in14QHu7UQISWcbuNKKk89UiVoxnu2VrbMlXd08GF07AMsHVen6hY/teuA9m264Ml1DkzGhOqX87eBjpq3iuz4uL6YyCulawdUZx/I852UOJKOHWWgUxTW0YN5wNlyslDAU9ruPs+rorfiwXMCj3l8TKbvtZ0lBJvBAbYPhTRR3aHJLSpyA7ZszsNTjUXii+QyOHfQjLnx+2zl43o0jGSXv2jnIoCPs4p5A1Rbcz80LFSBgXSMtdokCT8PVMKVayk2tztXHOArQU+KyEXYCOBQfrcv6tLa4tUxuuyXb4rL03L24qwIdr3FrLmnzG3dGAHDPHZDzf2FXz1wjFEOZms6OpbWa1NGtEAsRPlWjVJvXwtIL4X5UsXKPAh55kX/wV3/E1NWwmIPYazlDwlLjxxVEBF1qqSdx674T/+T9G0ipwv91zahVQ78IPxDnHhzTaPw366SPj/OS0L+vj+kCDjWGE4ObQgYD/ddtE4ygRlyp9WvH5rKhfGEwh80lzZupMS2109boyCmyzDzyBUgRB/HIWQaF44kIIfjp9rQDbGkoitAfQJjLh/4thpIaQrdItTyNFwWbJruqwiuH8Ndu6512bxwGacdvr/Seu69p4UFDVR3fyTh0FmekZe9+GO2tqT0Vir2znYzuNywe1FDNE3VwPCN56+Km8N6AgmoxBWhtC4pCpP6DDeCrBMOaqUMGnW1D/XPjiw4uE9VWA0eVgErstqEeNuQS4tCATx9Hk2ADwVxQwvFhZWeYsG3TZowtcWqzTgiCF6V4Li+OX4xKyDxz219OxMMXyQLY3BtTi+NsveR8rmRMXn6KHYrRpjlr3xORdkIJm1x2r2UKHb6/8R2DMrhveKpooPPnNDQinxzalfLvzSjDpfYPEio7ZGNhSU02wFREVmSDHHgOcdHlv/Fmsm4liFyXL0RDXQ0Oq4q04/876kXLNxum/pxXwVDP742K2QDOranDB7xo4wCYf39DHMQBDSxefSoAnyrLrrSuNdIDMaZ8HqLbWU8gW0hsU+pBro3udfu27h0azzFoGaZ27J8fiWBUffj/Lq/kvOg+tgyEzvkwSR3XSSE2gPwYSHlklURpKiug41amWYPuZYME9OnQqes4jVTpFuhBlhEPlLmY8i5dTsGTO1QudXVO9xzSwaSLOzqfiet3Vvf1ILdgF748EK6Quci0/k1JK3ftLw7lt7ZZmjXTS8H2wXHoBIqZP+o0qqjyVOAJiom4IdGrzMTOXQw9+lNJCQBwvmVaZN5AZxYu6BTp0WKIjzPSvz/ninKbOmTeNliX4giGjSWNMH/LwzVhCFP1tpZA9qXp9LKHbke087Si6yEL/t0UESNBcKgatlMhf6zFlcWw+EnF6W5S4G/jp4dHaWpwFMbu6hgePxR4jVKQXXmIYf1fx7P7I8KQg8P4QHQwlD44cuAHWQIOcMRdbeoE6E/oamBidEkRh1NOb5LRY407pwIFSnzW0BBxJ+oDoeLGeTfbFIzKtvuSohUDZTAUn/C70s48Wnz54+7WDRrG84tl37nUxEPJY95R9Ju3KzSC1Ssl3VApeGEp2P6ErucZ7rbjiLbZ32MlqUA/wGdYWDBUqzSYqsr3hANCswbbVTY77syrm+Nn4taw64BdykleDKNZjfhvEcGlBxUqDQrI31dVmD7gj/iejGRmrSbwD12M2DlOkb/Q1lsofhxicTbVTYEYemNc/py7fpDnDpk7bLJz7tYbvvbQAevCNEOFq9gPaJ7JiX3Y+ahTZvHkBJdxRlF2y2kyePdY+sEwysB2ll5UcI4AhUbrwWbHnegWwwwvGCLLXXIgp3hBUvoprQoFCqIqvfFSFr1cHBMZt1X8QCQi4GEFgWwUKCp+VaM0W/77nSz8y49D5vsOjwhPyCtbXHfmwbgSZkKkzSAEjAnnPFlehN9/hY0XGmdSL6dW9r5Y6pV7QCwIr1CsdVXgLSjsboSG79CtmuaZ9YWTgQs4UMYtkkD7CgeN5iUKJansBxhNYEfUfgcs837EgGCGXKojruGbnOjLw2TAKmXOzZvEfIBuUi9G3z6mxPRIeuE8uQMp4fzlAhJeYR9cHJm5BdmNN6OFJwT42otDnPESEqrm7Tt/P1FfhMUd15v0sq3p8WzjpfLINV6JH4TQFv0SYHn2rZjYRHGDjQKBXkZ2agomEgUx1BkBgBuwYL//2vwgLWzvwOuz7sT/4jMMi5na47gsStAzpyYB1fGLH4ZKw0pdrtaqkXkA7zX25KNQsW7TA67LclA1owUP6aN8szKw5A8GsO8b7Bdz+XwoWimsqsyzAeF6ZXIrqf2RVUaAQT9wpeo7pKCUbzVfFGTROUOyidYi7122VDi6SGQF+xDgY3uOKdL/i870A068tD16yZgHNXZU2HW9rGgSgXNocR4PcaB2qu0FQae7j1nuX6aFHrqIiDeHNNzlFzSm5exjRWVQwJ5giLJZIQzF27v8qN7+snT/0V5VyxpkPcjSNmBQ6Nml7WhYkiYNafjgYDvaHbctsQcS6zq4DFf25nPf7c6t9eTezgFBKo/XFiiqLUSkqJdgVoww1S5Q4qnAIMl1n5lIBtFdPhvfosLT9SpzUOv2QYtZBMZ6aUw5GOB/nKTTHDOIfwUjeFeywVvCuQKVVkcJNWCiJYwHy+3YZMDcNfdooY3Lo2TnLnz7DIOx/Jy62cfyjAhxREA3KFMnR5mnZ2c8qATVfPbXZpHcYCYjbwL6NeXWKYOx01xzDjD8pepFtWbgJoSIS3lgFrBkg5TJ/5y3tdg1mNm+gjxNlpAJWgxpz7a3EnZ16kaPNT2OnHiTq7Z4hCZjuMpDNBGAbHw6onSZdtPyCqkjDbziLD3EGd7QdluC+aD6KzR7IRsFuxQPWSnVVLrbEHE2dOwVYAHNO7Lr9YasksrKMfTztiuW2CeMtnRUi52tD0HUoiJ5vGnmMM0kldKQweog37rQV6xUj47TffuzXNn0Eiso39CBK9lN8/xUM/YKjT03aAcD6QpYF7F737LBGwEjGuiIkhzIZMy+Y81XjB6eFPvs8BnhJcgIDwjyIJeYlCYW346iuqz/XQyaMhJfUcAWU/r1HH6PTh7WYh/je86d5jlSx8dyyYTGyv64mzkdkgZMUJxsU5Sro7RdDDNERyPvU2AUHIq7VCcHc1VX++UmNh8LHOJDvwqN0c3JfeewzpqwlGnq+Rc5rWGs+nNrIM1UidTaG6eZeRRFREZI6R4Tai3FKN83EV0fzeIXPvvBtoVqguQvekSJ0BNZ5l2CeNVRF8dvKuU+gXyCdd26b5OYxdc2t7IZYUvS3wYImGJWQYtlsY+q5p1UePLMQbRTFAa2AKkqP8d7WB8Rx0KXgfF8zInZ+9QTqY9NpV3LAhtDPwL830x/IFj7KfVN8AxhHBrEu1pgJxUahJz74y4yPWCqGueVLS8sGlkpJCe1puqRGaIEd7tRj1b48g+tmD+3s5iBKq0VtgH66CiYPZGia8m23wlV856gQMFa2AYUI1xE6k4RDFziVuIFhjFFaDKWAbZkf4n43E7F/5ksN3WydkCSWbqtJce3RZTdTgCYAYS6jUAmTLIBh+/ICoqDT5Pw999wetIjGHr5oanaNbotsv736jNXESNq3rh+JtcdakKTBq/DbCCgnK32v0zcibxyG9UikityXGzrQdkKTp1zALYgxGqvtILLCBFJdrmw6zUXiJkEaz4K78XOurcn5RrjJYBoxoEsa0nU6W0TAgl3F/Bxuc+NSh9gPRDAgOXgK4BHZ6JN5M34+YVUMMbPCiosw1XNlRLBrsZkkOsnRA26QlRKbK3sS0wUsKTYJY8OYW2r3GWYrm2BTlTIZgjUSknR1nwrmfxLpTKdDBzB3ZtfdkUmyGSCV7eI8KfXiCrsY8GfXF8iPvz49iZVSO0GriEBViGUH1P/1cK366QiUlt65ok9PP7ZbUt+zZy1j9k/Q7BleGPnYGlMr5zVMkcf1+0Y1w1zODU2UP5K3Yc24PxRhQWiObDMLIQ1mSmnF7iITYpUaA6j8Wadly4lMFqINvYooc+GJuPwEYxSlUNsQS+OCpvYNHkJZyi1U1EWlG1csdYvF90FDMifghIeGjPFe1XlOaqJKBCoeEo2LDn2dtgUsvfjzYopRkFyew58H5gXLq/Yu9wfPgeC68p7e8wG/u/c9gYH2TOjd/lpMpo5SG2GL7cxkM2CL2I/d1bjoq8Lz8e+8jpfIEzp6YIOYIpftAv+Pdf36dpoDNi4GOOoHoSedBgWm5Osbv8VKS+cm1HJ9Qr5rflVOpOSfvSqpugY1Ve6jNt1re+o7rVKfyZxDVYAwfLSDmHuNaFoUV2euEyHzW7kfrW4+h9bDRAw8ooJLTdXa98WZizgjAQgW7xuJKg/0Q44lopiocy+pM8KJp4GObq5vlXPdacreBYn1Vt7ru2Aw5DcaCNjVyHF6QVAD/5kCa7gwyHgKiqVdUqpiGFVBr4dhGvYuooBNmuX4//aOdXppa0HelDIU3AvmNMt6IzYAg05szwonjxnkN24tswWrzRzYzC9Yi1MtUdgqNWFLF0HbRx+V1p9bjCmaY9zftJsVrbPcRJIQ1yRjdFcyYvaImFH9vATinsgh1lj+txwtm5iGNkjwaRuhxt/XRBynxWfNO1QHKSpg9NX91cpM8r5vXRi2/9/g7IcNv3Q1eUg2vUY1pz/ozSzcFyKlc6YXxC5P4DVJEPgqe0NZmvMfLDM1RHHRf+WoCJkiP0+mrKum4IvathYkbVOiz++ZPowxAAfrcv6tLa4tUxuuyXb4rL03K64GoDcbRe8Q63FK981KkJoqp3Ri01rxGdtSgyzm4m74B+ty/q0tri1TG67JdvisvTcrrgagNxtF7xDrcUr3zUqQmiqndGLTWvEZ3ZBj4KlguU1sSl00YYoY2dUwpXE9t8b2d9jXkIlGdXHXKfMkNg==
