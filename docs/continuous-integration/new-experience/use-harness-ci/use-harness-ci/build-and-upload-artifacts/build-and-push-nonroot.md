---
title: "build-and-push-nonroot"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push-nonroot.md
depth: 5
in_degree: 11
out_degree: 13
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How Kaniko, BuildX, and Drone Docker differ in privilege requirements
- How to enable root access for individual steps in a non-root stage
- How to use the Buildah plugin for non-root image builds

## Before you beginDirect link to heading(before-you-begin)
- **Harness CI pipeline**: You need a [CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).
- **Kubernetes cluster build infrastructure**: You need [Kubernetes cluster build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md) configured to .

### IntroductionDirect link to heading(introduction)

Building with non-root users may be necessary for an organization due to security or compliance requirements. This page describes how to build and push Docker images as a non-root user, and outlines Harness options and best practices for Kubernetes-based builds.
* * *

### Kaniko BuildsDirect link to heading(kaniko-builds)

By default, Harness uses Kaniko to build and push images in Kubernetes cluster build infrastructure.

**CHAINGUARD KANIKO FORK**

The Drone Kaniko Plugin uses [Chainguard's maintained Kaniko fork](https://github.com/chainguard-forks/kaniko/blob/main/README.md), ensuring continued security updates and improvements.
- **Kaniko does not require privileged mode** \(`privileged: false`\).
- **Kaniko can run as non-root** in many cases. Root access is only required when your Dockerfile performs privileged operations.
- **Security recommendation**: Run Kaniko in root mode only when your Dockerfile requires privileged operations.
- **If your Dockerfile requires privileged operations and your policy prohibits root:** Use the Buildah plugin described below.
- Kaniko is recommended for most security-conscious teams as it minimizes risk by not requiring privileged pods.

**WHEN TO USE ROOT MODE**

Kaniko requires root mode when your Dockerfile:
- Installs system packages \(apt, yum, apk\)
- Modifies root-owned directories
- Creates users or groups
- Changes file ownership with chown

For Dockerfiles that don't perform these operations, consider alternatives like Buildah.

To balance security and functionality, run the pipeline stage as non-root \(`runAsNonRoot: true`\) and set `runAsUser: 0` only on the Build and Push step when needed.
* * *

### BuildX BuildsDirect link to heading(buildx-builds)

You may also use BuildX by enabling the flag via Harness Support.
- **BuildX requires both root user and privileged mode** in Kubernetes.
- This tool provides the richest feature set, but is the least restrictive in terms of privileges, and is not recommended where least-privilege is a hard requirement.

**Privileged mode requirement for Buildx on Kubernetes**

Buildx is used as the build engine when the `CI_USE_BUILDX_ON_K8` feature flag is enabled on your account, or when [Docker Layer Caching \(DLC\)](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data/docker-layer-caching.md) is enabled on the Build and Push step. Buildx requires privileged mode, so Harness sets `privileged: true` on the step automatically at runtime. This does not appear in your pipeline YAML or the step settings UI.

If your stage infrastructure settings or the at the account, organization, or project level have `allowPrivilegeEscalation: false`, that setting conflicts with the step-level `privileged: true` Buildx introduces. Harness catches the conflict during Initialize and fails the pipeline before the stage runs.

If you set a security context field in the stage infrastructure, Harness uses that value. If you do not, Harness uses the CI default setting. A project-level value overrides an organization-level value, and an organization-level value overrides an account-level value.

To resolve it:
- Remove `allowPrivilegeEscalation: false` from your stage infrastructure settings or from the default settings at the account, organization, or project level, so Buildx can run. Alternatively, set `allowPrivilegeEscalation: true` explicitly in your stage infrastructure security context to override the inherited defaults, if your organization's security policies allow it.
- Revert to Kaniko, which does not require privileged mode: disable Docker Layer Caching on the step, and contact [Harness Support](mailto:support@harness.io) to disable `CI_USE_BUILDX_ON_K8` if the flag is enabled on your account.
* * *

### Drone DockerDirect link to heading(drone-docker)

You can also use [drone-docker](https://github.com/drone-plugins/drone-docker/blob/master/README.md) for image builds as a plugin step.
- This method is generally used for backwards compatibility or in specific CI workflows.
- **Privilege and user requirements will be similar to Docker/BuildX** \(privileged and root\).
* * *

### Individual Step Root / Buildah PluginDirect link to heading(individual-step-root-buildah-plugin)

If your Kubernetes cluster build infrastructure is configured to run as non-root \(`runAsNonRoot: true` and `runAsUser: 1000`\), you have two options for building images:
1. \(if allowed by policy\):
If your build infrastructure is set up for non-root execution \(`runAsNonRoot: true`\), but your security policy allows **Build and Push** to run as root, set **Run as User** to `0` for that step only. **This enables only that step to run as root.**
*If your security policy forbids root user entirely for all steps,* *running as a non-root user, with privileged mode enabled.*
2. :
If your policy does not allow root for any step, use the [Buildah plugin](https://plugins.drone.io/plugins/buildah) in a Plugin step, and specify a non-root UID \(`runAsUser: 1000`\). Buildah can run as a non-root user \(e.g., UID 1000\). However, **it still requires privileged mode** in Kubernetes \(except for some OpenShift SCC scenarios\). This is due to kernel-level operations required by Buildah, even in rootless mode.
Buildah requires special configuration for OpenShift clusters \(use the `anyuid` SCC and `privileged: false`\).
For standard Kubernetes clusters, `privileged: true` is required even for non-root user.
To use the Buildah plugin, your pipeline must meet these requirements:
  - [CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md)
  - [Kubernetes cluster build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md) set to
  - **For OpenShift Buildah users:** `anyuid` SCC is required. [OpenShift SCC documentation](https://docs.openshift.com/container-platform/3.11/admin_guide/manage_scc.md)
* * *

### Add a Plugin stepDirect link to heading(add-a-plugin-step)

At the point in your pipeline where you want to build and upload an image, add a [Plugin step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/plugin-step-settings-reference.md) that uses the `buildah` plugin.
- **Name:** Enter a name.
- **Container Registry:** Select a connector corresponding to your push destination.
 - Docker Hub: Docker connector
 - ACR: Azure connector
 - ECR: AWS connector
 - GAR/GCR: GCP connector
- **Image:** Specify the plugin image and tag to use, such as `plugins/buildah-docker:1.1.0-linux-amd64`. If you do not specify a tag, the `latest` tag is used by default. Go to an image's Docker Hub page to browse available tags:
 - ACR: [buildah-acr](https://hub.docker.com/r/plugins/buildah-acr/tags)
 - ECR: [buildah-ecr](https://hub.docker.com/r/plugins/buildah-ecr/tags)
 - GAR/GCR: [buildah-gcr](https://hub.docker.com/r/plugins/buildah-gcr)
 - Docker Hub: [buildah-docker](https://hub.docker.com/r/plugins/buildah-docker)
- **Privileged:** Set to `false` for OpenShift clusters; `true` for standard Kubernetes.
- **Run as User:** Specify the ID of the non-root user to use for this step, such as `1000`.
- **Settings:** Add the following settings as key-value pairs.
 - `repo`: The name of the repository where you want to store the image, for example, `<hub-user>/<repo-name>`. For private registries, specify a fully qualified repo name.
 - `tags`: Specify tags for your image.
 - `registry`: Specify the registry index, such as `https://index.docker.io/v2/`. The registry format for ECR is `aws_account_id.dkr.ecr.region.amazonaws.com`.
 - `dockerfile`: Specify the Dockerfile to use for the build.
 - `username`: Provide the username to access the push destination, either as plaintext or an referencing a [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets.md) or [pipeline variable](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/add-a-variable.md), such as `<+pipeline.variables.DOCKER_HUB_USER>`.
 - `password`: An referencing a [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets.md) or [pipeline variable](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/add-a-variable.md) containing the password to access the push destination, such as `<+pipeline.variables.DOCKER_HUB_SECRET>`.
 - For more information and additional settings, including AWS S3 settings, go to .

At the point in your pipeline where you want to build and upload an image, add a [Plugin step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/plugin-step-settings-reference.md) that uses the `buildah` plugin, for example:

This step requires the following specifications:
- `connectorRef`: Provide the ID of a Docker connector.
- `image`: Specify the plugin image and tag to use, such as `plugins/buildah-docker:1.1.0-linux-amd64`. If you do not specify a tag, the `latest` tag is used by default. Go to an image's Docker Hub page to browse available tags:
 - ACR: [buildah-acr](https://hub.docker.com/r/plugins/buildah-acr/tags)
 - ECR: [buildah-ecr](https://hub.docker.com/r/plugins/buildah-ecr/tags)
 - GAR/GCR: [buildah-gcr](https://hub.docker.com/r/plugins/buildah-gcr)
 - Docker Hub: [buildah-docker](https://hub.docker.com/r/plugins/buildah-docker)
- `privileged`: Set to `false` for OpenShift clusters. Set to `true` for non-OpenShift clusters.
- `runAsUser`: Specify the ID of the non-root user to use for this step, such as `1000`.
- `settings`: Add the following settings as key-value pairs.
 - `repo`: The name of the repository where you want to store the image, for example, `<hub-user>/<repo-name>`. For private registries, specify a fully qualified repo name.
 - `tags`: Specify tags for your image.
 - `registry`: Specify the registry index, such as `https://index.docker.io/v2/`. The registry format for ECR is `aws_account_id.dkr.ecr.region.amazonaws.com`.
 - `dockerfile`: Specify the Dockerfile to use for the build.
 - `username`: Provide the username to access the push destination, either as plaintext or an referencing a [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets.md) or [pipeline variable](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/add-a-variable.md), such as `<+pipeline.variables.DOCKER_HUB_USER>`.
 - `password`: An referencing a [Harness secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets.md) or [pipeline variable](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/add-a-variable.md) containing the password to access the push destination, such as `<+pipeline.variables.DOCKER_HUB_SECRET>`.
 - For more information and additional settings, including AWS S3 settings, go to .

**Buildah plugin settings**

For information about Buildah plugin settings, go to the [Buildah README](https://github.com/drone-plugins/drone-buildah/blob/master/README.md), the [Buildah Drone Plugins Marketplace page](https://plugins.drone.io/plugins/buildah), and the `main.go` file for each destination:
- [Docker main.go](https://github.com/drone-plugins/drone-buildah/blob/master/cmd/drone-docker/main.go)
- [ACR main.go](https://github.com/drone-plugins/drone-buildah/blob/master/cmd/drone-acr/main.go)
- [ECR main.go](https://github.com/drone-plugins/drone-buildah/blob/master/cmd/drone-ecr/main.go)
- [GAR/GCR main.go](https://github.com/drone-plugins/drone-buildah/blob/master/cmd/drone-gcr/main.go)

Many Buildah plugin settings correspond with settings for the built-in **Build and Push** steps. If you are encountering an error with the `buildah` plugin configuration, you can reference the settings definitions for the built-in steps for guidance on the expected value for the equivalent Buildah settings. However, keep in mind that the configuration for **Build and Push** steps \(such as field names and location in the YAML\) is not an exact match to the **Plugin** step configuration.

Destination

Buildah image

Buildah main.go

Equivalent Build and Push step

Docker Hub

`buildah-docker`

[Docker main.go](https://github.com/drone-plugins/drone-buildah/blob/master/cmd/drone-docker/main.go)

[Build and Push to Docker Registry](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md)

ACR

`buildah-acr`

[ACR main.go](https://github.com/drone-plugins/drone-buildah/blob/master/cmd/drone-acr/main.go)

[Build and Push to ACR](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-acr.md)

ECR

`buildah-ecr`

[ECR main.go](https://github.com/drone-plugins/drone-buildah/blob/master/cmd/drone-ecr/main.go)

[Build and Push to ECR](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-ecr-step-settings.md)

GAR

`buildah-grc`

[GCR main.go](https://github.com/drone-plugins/drone-buildah/blob/master/cmd/drone-gcr/main.go)

[Build and Push to GAR](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-gar.md)

### Stage YAML exampleDirect link to heading(stage-yaml-example)

This YAML example shows a Build \(`CI`\) stage with a Kubernetes cluster build infrastructure running as non-root \(`runAsNonRoot: true` and `runAsUser: "1000"`\) and a `Plugin` step running the Buildah plugin.

### Build an image without pushingDirect link to heading(build-an-image-without-pushing)

You can use your CI pipeline to test a Dockerfile used in your codebase and verify that the resulting image is correct before you push it to your Docker repository.

The following configuration is valid with the Docker Buildah plugin \(`plugins/buildah-docker`\) only. For other configurations, go to [Build without pushing](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md).
1. In your CI pipeline, go to the **Build** stage that includes the **Plugin** step with the Docker Buildah plugin.
2. In the **Build** stage's **Overview** tab, expand the **Advanced** section.
3. Select **Add Variable** and enter the following:
  - **Name:** `PLUGIN_DRY_RUN`
  - **Type:** **String**
  - **Value:** `true`
4. Save and run the pipeline.

## TroubleshootingDirect link to heading(troubleshooting)

Buildx fails because of privilege escalation conflict

If `allowPrivilegeEscalation: false` is set in your stage infrastructure or default settings, Buildx will fail during Initialize. Remove or override the setting in your stage security context, or revert to Kaniko by disabling Docker Layer Caching on the Build and Push step. Contact [Harness Support](mailto:support@harness.io) to disable `CI_USE_BUILDX_ON_K8` if it is enabled on your account.

Build fails with permission denied errors

Ensure your Kubernetes cluster build infrastructure is configured correctly. Go to [set up a Kubernetes cluster build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md) to review the security context settings.

## Next stepsDirect link to heading(next-steps)
- Go to [Build and Push steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md) to use the built-in build and push options.
- Go to [Build without pushing](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md) to test your Dockerfile without a push.
- Go to [Kubernetes cluster build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md) to configure non-root build settings.

| [Previous Build-only and Push-only Options for Docker Images](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-without-push.md) | [Next Copy images across registries](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/migrate-images.md) |

Last updated 1 month ago

Was this helpful?
```
        - step:
          type: Plugin
          name: buildah-docker
          identifier: buildahdocker
          spec:
           connectorRef: YOUR_DOCKER_CONNECTOR
           image: plugins/buildah-docker:1.1.0-linux-amd64
           privileged: true   # false for OpenShift with anyuid SCC
           settings:
            repo: myDockerHub1234/test
            tags: buildahtest
            registry: https://index.docker.io/v2/
            dockerfile: Dockerfile
            username: <+secrets.getValue("DOCKER_HUB_USER")>
            password: <+secrets.getValue("DOCKER_HUB_SECRET")>
           runAsUser: "1000"
```
```
  - stage:
    identifier: stage1
    type: CI
    name: stage1
    spec:
     cloneCodebase: true
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: YOUR_KUBERNETES_CLUSTER_CONNECTOR
       namespace: YOUR_NAMESPACE
       automountServiceAccountToken: true
       nodeSelector: {}
       containerSecurityContext:
        runAsNonRoot: true
        runAsUser: "1000"
       os: Linux
     execution:
      steps:
       - step:
         identifier: buildah plugin
         type: Plugin
         name: buildah_plugin
         spec:
          connectorRef: YOUR_DOCKER_CONNECTOR
          image: plugins/buildah-docker:1.1.0-linux-amd64
          privileged: true
          settings:
           repo: myhub/test-repo
           tags: builadhrootless
           registry: https://index.docker.io/v2/
           dockerfile: Dockerfile2
           username: <+pipeline.variables.DOCKER_HUB_USER>
           password: <+secrets.getValue("MyDockerPAT")>
          runAsUser: "1000"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.