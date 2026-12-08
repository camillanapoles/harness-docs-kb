---
title: "sam-build"
path: /continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-build.md
depth: 4
in_degree: 4
out_degree: 5
images_b64: 0
---
### What you will learnDirect link to heading(what-you-will-learn)
- What fields are available on the SAM Build step, which are required, and which are optional overrides.
- How to configure the `--use-container` flag and Docker registry credentials for container-based builds.
* * *

### Before you beginDirect link to heading(before-you-begin)
- **A SAM service:** Go to [SAM services](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-services.md) to configure the SAM directory manifest and values file.
- **A SAM infrastructure:** Go to [SAM infrastructure](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-infrastructure.md) to configure the AWS connector and region for the infrastructure definition.
- **A Docker in Docker background step** earlier in the stage when you use `--use-container`. Go to [Docker in Docker](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/docker-in-docker.md).
* * *

### SettingsDirect link to heading(settings)

The following fields are available in the SAM Build step.

Field

Required

Description

**Template File Path**

Optional

Path to the SAM template file relative to the SAM directory root, for example `template.yaml`. Defaults to `template.yaml`.

**Command Options**

Flags passed to `sam build`. Include `--use-container` to build Lambda packages inside a Lambda-compatible container.

**Pre-Execute Command**

Shell command to run before `sam build`, for example `npm install`. Useful for installing dependencies the build requires.

**Working Directory**

Working directory for the build. Derived from the service configuration.

**AWS Connector**

Yes

A Harness AWS connector with CloudFormation and S3 permissions. Derived from the infrastructure definition.

**Region**

The AWS region for the build, for example `us-east-1`. Derived from the infrastructure definition.

**Docker Retry Count**

Number of times Harness polls for a running Docker daemon before starting. Default: `3`. Requires the DinD background step.

**Docker Registry URL**

URL of the registry for the Lambda runtime build container, for example `https://index.docker.io/v2/`. Required when `--use-container` is set.

**Docker Registry Username**

Username for the container registry.

**Docker Registry Password**

Secret reference for the container registry password.

**Command Timeout**

Maximum time the step can run before Harness marks it failed, for example `10m`.

**Log Level**

Logging verbosity for the step. Default: `info`.

**Container Registry**

Harness connector for the registry that hosts the SAM plugin container image. Leave empty to use the default image from Docker Hub.

**Image**

Container image for the SAM Build step. Defaults to `harnessdev/aws-sam-dev:0.0.12`.

`--USE-CONTAINER`**REQUIREMENT**

Include `--use-container` in **SAM Build Command Options** to build Lambda packages inside a container that matches the Lambda execution environment. Without this flag, SAM builds on the host directly and may produce packages incompatible with the Lambda runtime.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [SAM Deploy](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-deploy.md) for the deploy step reference.
- Go to [AWS SAM overview](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments.md) for the full stage setup and runtime configuration.
- Go to [SAM services](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-services.md) for manifest and values.yaml configuration.

| [Previous Docker in Docker](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/docker-in-docker.md) | [Next SAM Deploy](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-deploy.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The SAM Build step runs `sam build` against the downloaded SAM directory manifest. When `--use-container` is set in the command options, the build runs inside a Lambda-compatible Docker container provided by the DinD background step. The step outputs the packaged application to `.aws-sam/build/` for the SAM Deploy step to use.

**Step Template ID:** `awsSamBuildStep`

**Step YAML**

```html
- name: AWS SAM Build
 id: awsSamBuildStep
 deploy:
  uses: awsSamBuildStep
  with:
   connector: <aws-connector>
   region: <aws-region>
   stack: <cloudformation-stack-name>
   cmd_opts: --use-container
   docker_retry_count: '3'
   registry_url: https://index.docker.io/v2/
   registry_username: <registry-username>
   registry_pwd: <registry-password-secret>
```