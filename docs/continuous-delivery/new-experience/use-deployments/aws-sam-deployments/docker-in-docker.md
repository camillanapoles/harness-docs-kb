---
title: "docker-in-docker"
path: /continuous-delivery/new-experience/use-deployments/aws-sam-deployments/docker-in-docker.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
### What you will learnDirect link to heading(what-you-will-learn)
- What the Docker in Docker background step does and why SAM Build requires it for container-based builds.
- How to configure the DinD step image and connector when your cluster cannot reach Docker Hub directly.
* * *

The Docker in Docker \(DinD\) step is a background step that runs a Docker daemon inside the Kubernetes pod for the duration of the SAM stage. SAM Build requires a running Docker daemon when `--use-container` is set in the build command options, so that Lambda packages are built inside a Lambda-compatible container rather than on the host directly.

Harness configures this step automatically when you select the AWS SAM Deploy strategy. For most deployments you do not need to change any settings. The only reason to modify this step is if your Kubernetes cluster cannot pull `docker:dind` from Docker Hub directly — in that case, update the **Image** and **Image connector** fields to point to your private registry.
* * *

### How it worksDirect link to heading(how-it-works)

When the stage starts, the DinD container launches and starts the Docker daemon process. The stage sets `/var/lib/docker` and `/var/run` as shared paths, which exposes the Docker socket to the SAM Build and SAM Deploy containers running in the same pod. SAM Build polls for a running daemon before starting \(controlled by **Docker Retry Count** on the build step\), then connects through the shared socket to build Lambda packages inside a container.

The DinD step runs as a background step — it does not complete on its own and stays active until the stage finishes.
* * *

### SettingsDirect link to heading(settings)

The following fields are available when you edit the Docker in Docker step.

Field

Required

Description

**Name**

Yes

Display name for the step. Default: `Docker in Docker`.

**Shell**

Optional

Shell used to run the script. Default: `Sh`.

**Script**

Script to run inside the container on startup.

**Environment variables**

No

Key-value pairs to set as environment variables inside the DinD container.

**Image**

The Docker image to run. Default: `docker:dind`.

**Image connector**

Harness connector for the registry that hosts the image. Default: `harnessImage` \(Docker Hub via Harness\).

**Pull**

Image pull policy. Default: `Always`.

**Entrypoint**

Override the container entrypoint.

**Args**

Arguments to pass to the container.

**DNS**

Custom DNS servers for the container.

**Environment**

Additional environment variables set at the container level.

**Extra hosts**

Additional host entries to add to `/etc/hosts` inside the container.

**Network**

Network mode for the container.
* * *

### Step YAMLDirect link to heading(step-yaml)
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [SAM Build](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-build.md) for the build step that connects to the Docker daemon this step provides.
- Go to [AWS SAM Deploy](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/aws-sam-deploy.md) for the full stage walkthrough including shared paths configuration.

| [Previous AWS SAM Deploy](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/aws-sam-deploy.md) | [Next SAM Build](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-build.md) |

Last updated 2 months ago

Was this helpful?
```
- name: Docker in Docker
 id: dind
 background:
  shell: sh
  container:
   image: docker:dind
   connector: account.harnessImage
   privileged: true
   pull: always
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.