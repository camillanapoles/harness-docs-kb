---
title: "run-docker-in-docker-in-a-ci-stage"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/run-docker-in-docker-in-a-ci-stage.md
depth: 5
in_degree: 3
out_degree: 14
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to configure a DinD Background step with privileged mode in a Kubernetes cluster build infrastructure
- How to add a Docker Run step that waits for the DinD service to initialize before running commands
- How to use stage variables and shared paths to support Docker commands in the build

## Before you beginDirect link to heading(before-you-begin)
- **Harness CI pipeline**: A [CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).
- **Kubernetes cluster build infrastructure**: DinD is required only for Kubernetes cluster build infrastructures. Go to [Kubernetes cluster build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md) to set up the infrastructure.
- **Docker connector**: A [Docker connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md) configured for your Docker registry.

### Kubernetes cluster build infrastructure requiredDirect link to heading(kubernetes-cluster-build-infrastructure-required)

Docker-in-Docker \(DinD\) with privileged mode is necessary only when using a [Kubernetes cluster build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md). For other infrastructure types, you can run Docker commands directly on the host.

### Privileged mode requiredDirect link to heading(privileged-mode-required)

Docker-in-Docker must run in privileged mode to work properly. Be aware that privileged mode provides full access to the host environment. For more information, go to the Docker documentation on [Runtime Privilege and Linux Capabilities](https://docs.docker.com/engine/reference/run/#runtime-privilege-and-linux-capabilities).

DinD is not supported on platforms that do not support privileged mode, such as those that run containers on Windows.

### Prepare a pipeline for DinDDirect link to heading(prepare-a-pipeline-for-dind)

You need a [pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md) that uses a [Kubernetes cluster build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md). DinD is necessary for Kubernetes cluster build infrastructures only. For other infrastructure types, you can run Docker commands directly on the host.

To demonstrate how to set up DinD in Harness CI, this topic creates a pipeline that includes a DinD Background step and a Run step that builds and pushes an image. If you want to follow this example, you can configure your **Build** stage as follows:
1. In your pipeline, select the **Build** stage, and then select the **Overview** tab.
2. Under **Stage Details**, disable **Clone Codebase**. The example pipeline created in this topic does not use a [default codebase](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md); instead, the codebase is cloned by commands in the .
3. Under **Shared Paths**, add the following two paths:
  - `/var/run`
  - `/var/lib/docker`
4. Expand **Advanced**, and add [stage variables](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) for your Docker Hub Personal Access Token \(PAT\) and any other values that you want to parameterize.
For passwords and Personal Access Tokens, select **Secret** as the variable type. For example, to add the Docker Hub PAT variable:
  - **Type:** Select **Secret**.
  - **Name:** Enter a name, such as `Docker Hub PAT`.
  - **Value:** Select a [Harness text secret](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md) containing your Docker Hub PAT.
5. Select the **Infrastructure** tab.
6. Under **Infrastructure**, select **Kubernetes**, and then configure a [Kubernetes cluster build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md).

### Add a DinD Background stepDirect link to heading(add-a-dind-background-step)

In your **Build** stage, select the **Execution** tab, and add a [Background step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) configured as follows:
1. For **Name**, enter `dind_Service`.
2. For **Container Registry**, select your [Docker connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md).
3. For **Image**, enter the name and tag for the image that you want to use to run DinD, such as [docker:dind](https://hub.docker.com/_/docker). In some cases, a fully qualified name \(FQN\) may be necessary. Go to for more information.
4. Under **Additional Configuration**, select **Privileged**. Docker-in-Docker to run correctly.
5. In **Entry Point**, you can provide a list of arguments, if needed. For example, the entry point for the `docker:dind` image is `docker-entrypoint.sh`. If you want to add a `--mtu` argument, you would include both the image entry point and the additional argument in the **Entry Point** specification.

### Add a Docker Run stepDirect link to heading(add-a-docker-run-step)

After the **Background** step, add a **Run** step to run your Docker commands. Configure the as follows:
1. Enter a **Name**.
2. For **Container Registry**, select your [Docker connector](../../../../../harness-platform/new-experience/harness-platform-resources/connectors/artifact-repositories/add-docker-connector.md).
3. For **Image**, enter the name and tag for the Docker image, with the Docker binary, that you want to use to execute the content of **Command**. In some cases, a fully qualified name \(FQN\) may be necessary. Go to for more information.
4. In **Command**, enter the shell commands you want to run in this step.
For example, the following commands clone a Git repo, build an image, and push the image to a Docker registry:

**VARIABLES AND EXPRESSIONS**

The variables referenced in this command, such as `$DOCKERHUB_PAT`, refer to [stage variables](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) that reference string values or [Harness text secrets](../../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-use-text-secrets.md).

These commands also use `<+pipeline.sequenceId>`, which is a [Harness expression](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/harness-variables.md) that prints the incremental build identifier.

**Wait for the container to initialize**

When the build runs and the container starts, the software inside the container takes time to initialize and start accepting connections. Give the service adequate time to initialize before trying to connect. To do this, you can use a `while` loop in your **Command**, such as:

You can also add steps to your pipeline that [run health checks on background services](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/health-check-services.md).

### DinD and Docker container logsDirect link to heading(dind-and-docker-container-logs)

When you run your pipeline, you can review the step logs on the [Build details page](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md).

**Container Registry and Image**

The build environment must have the necessary binaries for the **DinD** step. Depending on the stage's build infrastructure, **DinD** steps can use binaries that exist in the build environment, or use **Container Registry** and **Image** to pull an image, such as a public or private Docker image, that contains the required binaries.

### Pipeline YAML exampleDirect link to heading(pipeline-yaml-example)

The following YAML example defines a pipeline that:
- Uses a .
- Has a
- Has a .

This example does not use a default codebase \(`cloneCodebase: false`\). Instead, the codebase is cloned by commands in the `Run` step.

## TroubleshootingDirect link to heading(troubleshooting)

Does CI support running Docker-in-Docker images?

Go to in the CI Knowledge Base.

Cannot connect to Docker daemon with Docker-in-Docker Background step

Go to in the CI Knowledge Base.

Can I use an image that does not have a shell in a Run step?

Go to in the CI Knowledge Base.

What does the "Failed to get image entrypoint" error indicate in a Kubernetes cluster build?

Go to in the CI Knowledge Base.

How do I start a service that would usually be started by the default entry point?

Go to in the CI Knowledge Base.

## Next stepsDirect link to heading(next-steps)
- Go to [Background step settings](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/background-step-settings.md) to configure Background steps for different services and build infrastructures.
- Go to [Run health checks on background services](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/health-check-services.md) to verify the DinD service is ready before running Docker commands.
- Go to [Build and push to Docker Registry](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md) to push images after building.

| [Previous Run health checks on background services](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/manage-dependencies/health-check-services.md) | [Next Share & Cache CI Data](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/caching-ci-data.md) |

Last updated 6 days ago

Was this helpful?
```
entrypoint:
 - docker-entrypoint.sh
 - "--mtu=1450"
```
```php
apk add git
git --version
git clone https://github.com/$GITHUB_USERNAME/$GITHUB_REPO
cd $GITHUB_REPO

docker build -t $DOCKER_IMAGE_LABEL
docker tag $DOCKER_IMAGE_LABEL $DOCKERHUB_USERNAME/$DOCKER_IMAGE_LABEL:<+pipeline.sequenceId>
docker push $DOCKERHUB_USERNAME/$DOCKER_IMAGE_LABEL:<+pipeline.sequenceId>
```
```bash
while ! docker ps ;do
   echo "Docker not available yet"
done
echo "Docker Service Ready"
docker ps
```
```php
pipeline:
 name: dind-background-step-demo
 identifier: dindbackgroundstepdemo
 projectIdentifier: default
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: build
    identifier: build
    type: CI
    spec:
     cloneCodebase: false
     execution:
      steps:
       - step:
         type: Background
         name: Background
         identifier: Background
         spec:
          connectorRef: YOUR_DOCKER_CONNECTOR_ID
          image: docker:dind
          shell: Sh
          privileged: true
       - step:
         type: Run
         name: Run
         identifier: Run
         spec:
          connectorRef: YOUR_DOCKER_CONNECTOR_ID
          image: docker:run_step_image
          shell: Sh
          command: |-
           while ! docker ps ;do
              echo "Docker not available yet"
           done
           echo "Docker Service Ready"
           docker ps

           apk add git
           git --version
           git clone https://github.com/john-doe/$GITHUB_REPO
           cd $GITHUB_REPO

           echo $DOCKERHUB_PAT > my_password.txt
           cat my_password.txt | docker login --username $DOCKERHUB_USERNAME --password-stdin

           docker build -t $DOCKER_IMAGE_LABEL .
           docker tag $DOCKER_IMAGE_LABEL $DOCKERHUB_USERNAME/$DOCKER_IMAGE_LABEL:<+pipeline.sequenceId>
           docker push $DOCKERHUB_USERNAME/$DOCKER_IMAGE_LABEL:<+pipeline.sequenceId>
          privileged: false
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: YOUR_K8S_CLUSTER_CONNECTOR_ID
       namespace: YOUR_K8S_NAMESPACE
       nodeSelector: {}
       os: Linux
     sharedPaths:
      - /var/run
      - /var/lib/docker
    variables:
     - name: DOCKERHUB_USERNAME
      type: String
      description: ""
      value: jdoe
     - name: DOCKERHUB_PAT
      type: Secret
      description: ""
      value: jdoedockerhubpat
     - name: GITHUB_USERNAME
      type: String
      description: ""
      value: j-doe
     - name: GITHUB_REPO
      type: String
      description: ""
      value: codebaseAlpha
     - name: GITHUB_PAT
      type: Secret
      description: ""
      value: jdoegithubpat
     - name: DOCKER_IMAGE_LABEL
      type: String
      description: ""
      value: dind-bg-step
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CI pipelines that use a [Kubernetes cluster build infrastructure](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure.md) need Docker-in-Docker \(DinD\) if you need to run Docker commands as part of the build process. For example, if you want to build images from [two separate codebases in the same pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md): One with a [Build and Push to Docker step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-docker-registry.md) and another with Docker commands in a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md).

To configure DinD in Harness CI, you need to add a and a to your .