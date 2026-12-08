---
title: "deploy-aca"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/deploy-aca.md
depth: 6
in_degree: 5
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to meet the for the Deploy step
- How the step
- How to configure for immediate cutover or progressive Canary shifting
- How to read and place the step in a
* * *

## Before you beginDirect link to heading(before-you-begin)

Confirm the following before you add the Deploy step:
- **Container Step Group**: Add this step inside a Container Step Group. The step runs as a containerized task and needs the container infrastructure from the step group.
- **Download Manifests**: Add a Download Manifests step before Deploy to fetch manifest files from your manifest store. Go to [Download Manifests](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/download-manifests.md) to configure that step.
- **Prepare Rollback Data**: Add an Azure Container Apps Prepare Rollback Data step before Deploy to capture the current state for rollback. Go to [Azure Container Apps Prepare Rollback Data](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/prepare-rollback-data.md) to configure that step.
- **Canary context**: For a full Canary flow with progressive traffic shifting, go to [Canary deployment](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/canary-deployment.md) to configure the step group.
* * *

## What this step doesDirect link to heading(what-this-step-does)

The Azure Container Apps Deploy step performs the following operations:
1. **Parses the manifest**: Reads the Azure Container Apps manifest to extract configuration.
2. **Prepares deployment**: Injects the container image URL from your artifact configuration and sets deployment options.
3. **Deploys container app**: Creates or updates the Azure Container App with the new revision.
4. **Finalizes outputs**: Waits for deployment to stabilize and outputs revision details and instance status.

This step creates a new immutable revision of your container app. By default \(`skipTrafficShift: false`\), traffic shifts immediately to the new revision upon deployment. When **Skip Traffic Shift** is enabled \(`true`\), the step creates the revision without shifting traffic, and traffic shifting is performed in subsequent Azure Container Apps Traffic Shift steps.
* * *

## Deployment phasesDirect link to heading(deployment-phases)

The step executes in four phases. The following subsections describe each phase and show sample log lines.

### Phase 1: Parse manifestDirect link to heading(phase-1-parse-manifest)

Harness reads the Azure Container Apps manifest to extract the container app name and validate the configuration.

### Phase 2: Prepare deploymentDirect link to heading(phase-2-prepare-deployment)

Harness prepares the deployment by doing the following:
- Determining the Azure region from the managed environment
- Injecting the container image URL from your artifact configuration \(replaces `placeholder` in the manifest\)
- Configuring traffic behavior based on the **Skip Traffic Shift** setting
- Setting the active revisions mode \(`Single` or `Multiple`\)

### Phase 3: Deploy container appDirect link to heading(phase-3-deploy-container-app)

Harness deploys the container app to Azure. If the container app does not exist, it creates a new one. If it already exists, it creates a new revision with the updated configuration.

### Phase 4: Finalize outputsDirect link to heading(phase-4-finalize-outputs)

Harness waits for the deployment to stabilize \(typically 1 minute\) and then outputs the current state, including:
- Active revisions and their status
- Replica counts
- Current traffic distribution
- Instance details
* * *

## Step parametersDirect link to heading(step-parameters)

The following table lists the Deploy step parameters.

Parameter

Description

Required

**Name**

Display name for the step

No

**Timeout**

Maximum time allowed for the step to complete \(default: `30m`\)

**Skip Traffic Shift**

Controls traffic behavior for the deployed revision

### Skip Traffic ShiftDirect link to heading(skip-traffic-shift)

This parameter controls whether traffic is shifted to the new revision immediately upon deployment.

**Skip Traffic Shift disabled \(default: false\)**
- Traffic shifts to the new revision immediately upon deployment.
- This is the default behavior for basic deployments where you want immediate cutover to the new version.
- Suitable for standard deployments without progressive traffic shifting.

**Skip Traffic Shift enabled \(true\)**
- The Deploy step only creates the new revision without shifting traffic to it.
- Traffic shifting is performed in subsequent Azure Container Apps Traffic Shift steps.
- This gives you full control over when and how traffic moves to the new revision.
- Recommended for progressive Canary deployments where you want gradual traffic shifting.
- Allows you to add multiple Traffic Shift steps to increase traffic in increments.
* * *

## Container configurationDirect link to heading(container-configuration)

The following table lists the container settings for the plugin that runs the step.

**Container Registry**

Harness connector for authenticating to your container registry. This connector pulls the deployment plugin image.

**Image**

The deployment plugin container image. Use the official Harness image: [`harness/azure-container-apps-plugin:0.0.1-linux-amd64`](https://hub.docker.com/r/harness/azure-container-apps-plugin/tags)

**Image Pull Policy**

Policy for pulling the container image \(default: `Always`\)

**Resources**

Resource limits for the container \(for example, `512Mi` memory, `0.5` CPU\)
* * *

## OutputDirect link to heading(output)

The step outputs information about the deployed revision:
- **Revision name**: The name of the newly created revision \(for example, `aca-aut-test--0000001`\)
- **Revision status**: Current status of the revision \(`Running`, `Provisioning`, and similar values\)
- **Replica count**: Number of running replicas
- **Traffic percentage**: Current traffic weight assigned to this revision
- **Instances**: List of running instances with their status

You can reference the revision name in subsequent steps using expressions. The following expression shows the pattern:
* * *

## Example log outputDirect link to heading(example-log-output)

The following example shows a complete Deploy step log:
* * *

## Usage in pipelineDirect link to heading(usage-in-pipeline)

Place the Azure Container Apps Deploy step after the Download Manifests and Prepare Rollback Data steps, and before any Traffic Shift steps in your deployment step group.

YAML example
* * *

## Next stepsDirect link to heading(next-steps)
- [Canary deployment](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/canary-deployment.md): Configure a full Canary step group with progressive traffic shifting.
- [Azure Container Apps Traffic Shift](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/traffic-shift.md): Shift traffic across revisions after Deploy.
- [Azure Container Apps Prepare Rollback Data](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/prepare-rollback-data.md): Capture rollback state before Deploy.
- [Azure Container Apps documentation](https://learn.microsoft.com/en-us/azure/container-apps/): Review Microsoft Azure Container Apps concepts.

| [Previous Azure Container Apps Prepare Rollback Data](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/prepare-rollback-data.md) | [Next Azure Container Apps Traffic Shift](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/traffic-shift.md) |

Last updated 6 days ago

Was this helpful?
```
[INFO] Phase 1/4: Parsing manifest
[INFO] Container App: aca-aut-test
```
```
[INFO] Phase 2/4: Preparing deployment
[INFO] Using location from managed environment: East US
[INFO] Injecting image URL: index.docker.io/library/nginx:stable-otel
[INFO] Traffic will be forced to latest revision
[INFO] Setting active revisions mode: Single
```
```
[INFO] Phase 3/4: Deploying container app
[INFO] Deploying container app completed (took 16s)
[INFO] Container App deployed successfully: aca-aut-test
```
```
[INFO] Phase 4/4: Finalizing outputs
[INFO] Waiting 1 minute for deployment to stabilise...
[INFO] Revisions:
[INFO] Revision: aca-aut-test--0000001, Status: Running, Replicas: 1, Traffic: 0%
[INFO] Instances:
[INFO] Instance: aca-aut-test--0000001-7c7fd9f49c-bpfcb, Revision: aca-aut-test--0000001, Status: Running
```
```
<+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_GROUP_ID.steps.DEPLOY_STEP_ID.output.revisionName>
```
```
---------------INPUT PARAMETERS---------------
 - [AZURE_CONTAINER_APPS_STEP_TYPE] Step Type: AzureContainerAppsDeploy
 - [AZURE_MANAGED_ENVIRONMENT] Managed Environment: aaakash
 - [AZURE_RESOURCE_GROUP] Azure Resource Group: cdp-automation-test
 - [AZURE_SUBSCRIPTION_ID] Azure Subscription ID: 20d6a917-99fa-4b1b-9b2e-a3d624e9dcf0
 - [AZURE_CONTAINER_IMAGE_URL] Container Image URL: index.docker.io/library/nginx:stable-otel
 - [AZURE_MANIFEST_FILE_PATH] Manifest File Path: /harness/m1/acaManifest
 - [AZURE_FORCE_TRAFFIC_TO_LATEST] Force Traffic To Latest: true
 - [TIMEOUT] Timeout: 30m
----------------------------------------------

---------------PARAM VALIDATION---------------
All looks good
----------------------------------------------

[INFO] Setting up authentication
[INFO] Using Azure Public cloud
[INFO] Using Service Principal with Secret authentication
[INFO] Phase 1/4: Parsing manifest
[INFO] Container App: aca-aut-test
[INFO] Phase 2/4: Preparing deployment
[INFO] Using location from managed environment: East US
[INFO] Injecting image URL: index.docker.io/library/nginx:stable-otel
[INFO] Traffic will be forced to latest revision
[INFO] Setting active revisions mode: Single
[INFO] Phase 3/4: Deploying container app
[INFO] Deploying container app completed (took 16s)
[INFO] Container App deployed successfully: aca-aut-test
[INFO] Phase 4/4: Finalizing outputs
[INFO] Waiting 1 minute for deployment to stabilise...
[INFO] Revisions:
[INFO] Revision: aca-aut-test--0000001, Status: Running, Replicas: 1, Traffic: 0%
[INFO] Instances:
[INFO] Instance: aca-aut-test--0000001-7c7fd9f49c-bpfcb, Revision: aca-aut-test--0000001, Status: Running
[INFO] Azure Container Apps plugin execution successfully completed
```
```
- step:
  type: AzureContainerAppsDeploy
  name: Azure_Container_Apps_Deploy
  identifier: Azure_Container_Apps_Deploy
  spec:
   connectorRef: account.harnessImage
   image: harness/azure-container-apps-plugin:0.0.1-linux-amd64
   imagePullPolicy: Always
   skipTrafficShift: true
   resources:
    limits:
     memory: 512Mi
     cpu: 0.5
  timeout: 30m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Azure Container Apps Deploy step creates a new revision of your Azure Container App with the updated container image and configuration. Use this topic to understand the step phases, parameters, outputs, and YAML.