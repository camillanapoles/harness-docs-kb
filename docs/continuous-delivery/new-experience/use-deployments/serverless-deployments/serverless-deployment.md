---
title: "values.yaml"
path: /continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-deployment.md
depth: 4
in_degree: 5
out_degree: 5
images_b64: 0
---
# values.yaml
artifactPath: <+artifact.path>
```
```
package:
artifact: /harness/artifacts/primary/handler1.zip
```
```bash
cd "$(echo ${PLUGIN_WORK_DIR} | tr -d '"' | sed 's:/*$::')"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Serverless Lambda deployment in Harness packages and deploys your Lambda functions using the Serverless Framework CLI. You select a deployment strategy when adding the stage, and Harness adds the required steps automatically.

**Stage YAML**

The following is a complete Serverless Lambda stage YAML with the rollback strategy configured:

```bash
stages:
- name: Deploy Serverless Lambda
id: Deploy_Serverless_Lambda
service: <service-id>
environment:
id: <environment-id>
deploy-to: <infrastructure-id>
steps:
 - name: Serverless Package
id: serverlessPackageStep
template:
uses: serverlessPackageStep
with:
pre_exec_cmd: cd "$(echo ${PLUGIN_WORK_DIR} | tr -d '"' | sed 's:/*$::')" && npm install
 - name: Serverless Deploy
id: serverlessDeployStep
template:
uses: serverlessDeployStep
with:
pre_exec_cmd: cd "$(echo ${PLUGIN_WORK_DIR} | tr -d '"' | sed 's:/*$::')" && npm install
cmd_opts: --aws-s3-accelerate
rollback:
 - group:
steps:
   - name: Serverless Rollback
id: serverlessRollbackStep
template:
uses: serverlessRollbackStep
on-failure:
errors: all
action: stage-rollback
runtime:
kubernetes:
namespace: <k8s-namespace>
connector: <k8s-connector-id>
pull: always
timeout: 10m
```
* * *

### What you will learnDirect link to heading(what-you-will-learn)
- How Harness configures and executes a Serverless Lambda deployment.
- How to configure the Package, Deploy, and Rollback steps.
- The full deployment execution sequence, including rollback behavior.
- How to select container images and configure the runtime environment.
* * *

## Before you beginDirect link to heading(before-you-begin)

Ensure the following are in place before configuring a Serverless Lambda deployment:
- A configured [Serverless service](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-services.md) with a manifest and artifact source.
- A configured [Serverless infrastructure](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-infrastructure.md) with an AWS connector, region, and stage.
- A Kubernetes cluster that the delegate can reach, to run the containerized step containers.
* * *

## Deployment strategyDirect link to heading(deployment-strategy)

Serverless Lambda supports one deployment strategy: **Serverless Deployment With Rollback**.

When you add a Serverless Lambda stage, Harness automatically adds three steps:

Section

Step

What it does

Execution

**Package**

Runs `serverless package` to bundle Lambda functions and prepare the CloudFormation template.

**Deploy**

Runs `serverless deploy` to create or update the CloudFormation stack and activate the new Lambda versions.

**Rollback**

Restores the deployment to the state captured before the Deploy step ran.

Rollback state is captured automatically before the Deploy step runs; it is not a separate step you configure. If the Deploy step fails, Harness triggers the Rollback step using the saved state. Go to for the full execution flow.
* * *

## Configure the Package stepDirect link to heading(configure-the-package-step)

The Package step runs `serverless package` to bundle your Lambda functions and prepare the CloudFormation template.

Field

Required

Description

**Name**

Yes

Display name for this step in the stage canvas.

**Container Registry**

A connector pointing to the registry that hosts the step image.

**Image**

The `serverless-plugin` image and tag to use. Use the tag that matches your Lambda function's runtime.

**Command Options**

No

Additional flags passed to `serverless package`, for example `--verbose`. Appended after `--stage` and `--region`.

**Pre-Execute Command**

Shell command that runs before the step logic. Use this to install dependencies or navigate to a sub-directory.

**Environment Variables**

Key-value pairs injected into the container.
* * *

## Configure the Deploy stepDirect link to heading(configure-the-deploy-step)

The Deploy step runs `serverless deploy` to create or update the CloudFormation stack and register the new Lambda function versions.

The `serverless-plugin` image and tag to use. Use the same image as the Package step.

Additional flags passed to `serverless deploy`, for example `--aws-s3-accelerate`. Appended after `--stage` and `--region`.

Shell command that runs before the step logic.

Key-value pairs injected into the container. For Serverless V4, add `SERVERLESS_ACCESS_KEY` here.
* * *

## Configure the Rollback stepDirect link to heading(configure-the-rollback-step)

The Rollback step is added to the rollback section of the stage inside a step group. Toggle **Rollback** in the execution view to see and configure it.

The `serverless-plugin` image and tag to use.

Shell command that runs before the step logic, for example `npm install`.

When triggered, the Rollback step restores the AWS CloudFormation stack for your Serverless service to its previous state.
* * *

## Deployment execution sequenceDirect link to heading(deployment-execution-sequence)

When a Serverless Lambda stage triggers, Harness runs a set of platform-managed steps before your configured Package and Deploy steps execute. The full sequence, from trigger to completion, is:

**Initialize**

Prepares the container runtime environment.

**Service**

Fetches manifest files and artifact metadata from their configured sources.

**Infrastructure**

Resolves AWS credentials from the connector in the infrastructure definition.

**Harness Manifest Rendering**

Downloads manifest files into the container at `/harness/<manifest-id>/<folder-path>/`. Searches for `serverless.yml`, `serverless.yaml`, `serverless.json`, or `serverlessDefaultStack.yml` in the configured folder path.

**Harness Manifest Templating**

Renders Go template expressions in the manifest using the values YAML file. Updates the manifest in place at its fetched path.

**Resource Constraint**

Checks pipeline concurrency limits.

Downloads the artifact \(**Download Artifact Action**\), then runs `serverless package` \(**Serverless Package Action**\).

Downloads the artifact again \(**Download Artifact Action**\), captures the current stack state for rollback, then runs `serverless deploy` \(**Serverless Deploy Action**\). After a successful deploy, fetches the updated stack template to record deployed function and endpoint details.

### Artifact path in the containerDirect link to heading(artifact-path-in-the-container)

Both the Package and Deploy steps download the artifact to `/harness/artifacts/primary/<filename>`. This path is also available as the `ARTIFACT_DOWNLOAD_PATH` environment variable.

When using a values YAML file, map the artifact path expression so the rendered manifest points to this location:

After templating, `serverless.yaml` contains the resolved path:

The Serverless CLI reads this path when packaging and uploads the artifact to S3 under the key prefix `serverless/<service>/<stage>/code-artifacts/`.

### Stack nameDirect link to heading(stack-name)

The Serverless Framework creates a stack named `<service>-<stage>`. The `<service>` value comes from the `service:` field in `serverless.yaml`. The `<stage>` value comes from the **Stage** field in the infrastructure definition.

### First deploymentDirect link to heading(first-deployment)

On a first deployment, no prior stack exists. The deploy step detects this and proceeds without saved rollback state. If the deployment fails, the Rollback step exits without action. Delete the incomplete stack from the AWS console before retrying.

### Subsequent deploymentsDirect link to heading(subsequent-deployments)

Before the Deploy step runs, the platform captures the current stack state. If the deployment fails, the Rollback step uses the saved state to restore all Lambda functions to their previous version.
* * *

## Select container imagesDirect link to heading(select-container-images)

Each step requires a container registry connector and an image. The image tag encodes the Lambda runtime and the Serverless Framework version, for example `nodejs20.x-3.39.0-1.1.0-beta-linux-amd64`. Use the tag that matches your Lambda function's runtime and the Serverless Framework version you want to deploy with.
* * *

## Use the manifest directory in pre-execute commandDirect link to heading(use-the-manifest-directory-in-pre-execute-command)

After the manifest download runs, the manifest is placed in a directory available via the `PLUGIN_WORK_DIR` environment variable. Use this in the **Pre-Execute Command** to navigate to the manifest directory before running custom commands:
* * *

## Serverless V4 authenticationDirect link to heading(serverless-v4-authentication)

Serverless Framework V4 requires CLI authentication. Add a `SERVERLESS_ACCESS_KEY` environment variable to the Deploy step with a Harness secret that holds your Serverless access key.

**Breaking change in V4**

Upgrading from V3 to V4 requires adding `SERVERLESS_ACCESS_KEY` to all steps. Existing V3 deployments should be tested before switching to V4.
* * *

## Rollback behaviorDirect link to heading(rollback-behavior)

When the Deploy step fails, Harness triggers the Rollback step in the stage rollback section. The Rollback step restores the AWS CloudFormation stack to the state captured before the Deploy step ran.

Go to and in the execution flow section above for details on how stack state is captured.

One additional case applies:
- **Rollback not configured:** If the Rollback step is missing from the rollback section, or the stage failure strategy is not set to **Stage Rollback**, no rollback runs on failure.
* * *

## Stage YAML fieldsDirect link to heading(stage-yaml-fields)

Key fields in the stage YAML above:

YAML key

UI label

`pre_exec_cmd`

`cmd_opts`

Additional flags appended to the Serverless CLI command.

`on-failure.action: stage-rollback`

Failure strategy

Triggers the rollback section when any step in the stage fails.

`runtime.kubernetes`

Runtime Environment

The Kubernetes cluster used to run the step containers.
* * *

## LimitationsDirect link to heading(limitations)

**Unsupported features**
- **Sidecar artifacts:** The `serverless-plugin` container image processes only the primary artifact. If you add a sidecar artifact, the sidecar expression is not resolved and the deployment fails.
- **Serverless V4 with a custom config file and a default**`serverless.yml`**in the same directory:** V4 reads the default filename even when `--config` is set, and fails if the default file is invalid. Remove or rename `serverless.yml` when using a custom config file path with V4.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Serverless Package](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-package.md) to review the Package step parameters.
- Go to [Serverless Deploy](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-package/serverless-deploy.md) to review the Deploy step parameters.
- Go to [Serverless Rollback](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-package/serverless-rollback.md) to review the Rollback step parameters.

| [Previous Serverless infrastructure](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-infrastructure.md) | [Next Step Library](../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments/serverless-package.md) |

Last updated 2 months ago

Was this helpful?
```