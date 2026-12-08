---
title: "sam-deploy"
path: /continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-deploy.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
### What you will learnDirect link to heading(what-you-will-learn)
- What fields are available on the SAM Deploy step, including the required Stack field and common deploy flags.
- How CloudFormation handles stack rollback automatically when a deployment fails.
* * *

### Before you beginDirect link to heading(before-you-begin)
- **A SAM service:** Go to [SAM services](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-services.md) to configure the SAM directory manifest and values file.
- **A SAM infrastructure:** Go to [SAM infrastructure](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-infrastructure.md) to configure the AWS connector and region for the infrastructure definition.
- **A SAM Build step** earlier in the stage, which produces the build output this step packages. Go to [SAM Build](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-build.md).
* * *

### SettingsDirect link to heading(settings)

The following fields are available in the SAM Deploy step.

Field

Required

Description

**Stack**

Yes

The CloudFormation stack name to create or update.

**Template File Path**

Optional

Path to the SAM template file relative to the SAM directory root, for example `template.yaml`. Defaults to `template.yaml`.

**Command Options**

Flags passed to `sam deploy`, for example `--capabilities CAPABILITY_IAM --resolve-s3 --no-fail-on-empty-changeset`.

**Pre-Execute Command**

Shell command to run before `sam deploy`, for example `npm install`.

**Working Directory**

Working directory for the deploy. Derived from the service configuration.

**AWS Connector**

A Harness AWS connector with CloudFormation and S3 permissions. Derived from the infrastructure definition.

**Region**

The AWS region to deploy to. Derived from the infrastructure definition and passed as `--region` to `sam deploy` automatically.

**Docker Registry URL**

URL of the container registry, for example `https://index.docker.io/v2/`.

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

Container image for the SAM Deploy step. Defaults to `harnessdev/aws-sam-dev:0.0.12`.

**COMMON DEPLOY FLAGS**

`--capabilities CAPABILITY_IAM` is required when your SAM template creates IAM roles or policies. `--resolve-s3` tells SAM to automatically create an S3 bucket for deployment artifacts. `--no-fail-on-empty-changeset` prevents the step from failing when there are no changes to deploy.
* * *

### Rollback behaviorDirect link to heading(rollback-behavior)

CloudFormation handles rollback implicitly. If the SAM Deploy step fails mid-update, CloudFormation automatically rolls the stack back to its last stable state. On a first deployment failure where no previous stack state exists, CloudFormation deletes the partially created stack. Harness does not issue a separate rollback command.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [SAM Build](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-build.md) for the build step reference.
- Go to [AWS SAM overview](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments.md) for the full stage setup and runtime configuration.
- Go to [SAM infrastructure](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-infrastructure.md) for connector and region configuration.

| [Previous SAM Build](../../../../continuous-delivery/new-experience/use-deployments/aws-sam-deployments/sam-build.md) | [Next AWS ECS](../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The SAM Deploy step runs `sam deploy` to package the SAM Build output to S3 and create or update the target CloudFormation stack. The step waits for the stack to reach a stable state and prints CloudFormation events and stack outputs to the step log.

**Step Template ID:** `awsSamDeployStep`

**Step YAML**

```bash
- name: AWS SAM Deploy
 id: awsSamDeployStep
 deploy:
  uses: awsSamDeployStep
  with:
   connector: <aws-connector>
   region: <aws-region>
   stack: <cloudformation-stack-name>
   cmd_opts: --capabilities CAPABILITY_IAM --resolve-s3 --no-fail-on-empty-changeset
   registry_url: https://index.docker.io/v2/
   registry_username: <registry-username>
   registry_pwd: <registry-password-secret>
```