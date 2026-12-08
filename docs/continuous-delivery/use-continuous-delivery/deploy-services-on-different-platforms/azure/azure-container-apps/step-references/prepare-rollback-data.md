---
title: "prepare-rollback-data"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/prepare-rollback-data.md
depth: 6
in_degree: 6
out_degree: 3
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to meet the for the Prepare Rollback Data step
- How the step
- How to configure and
- How to read and place the step in a
* * *

## Before you beginDirect link to heading(before-you-begin)

Confirm the following before you add the Prepare Rollback Data step:
- **Container Step Group**: Add this step inside a Container Step Group. The step runs as a containerized task and needs the container infrastructure from the step group.
- **Download Manifests**: Add a Download Manifests step before Prepare Rollback Data to fetch manifest files from your manifest store. Go to [Download Manifests](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/download-manifests.md) to configure that step.
- **Canary context**: For a full Canary flow with progressive traffic shifting, go to [Canary deployment](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/canary-deployment.md) to configure the step group.
* * *

## What this step doesDirect link to heading(what-this-step-does)

The Prepare Rollback Data step performs the following operations:
1. **Parses the manifest**: Reads the Azure Container Apps manifest to identify the container app name and configuration.
2. **Fetches current app state**: Retrieves the current state of the container app from Azure, including:
  - Active revisions and their traffic weights
  - Current traffic configuration
  - Revision names and status
  - Container app configuration settings
3. **Saves rollback data**: Stores this information for use by the rollback step if deployment fails.

This step ensures that if something goes wrong during deployment, Harness can restore your container app to its previous state, including traffic distribution across revisions.
* * *

## Deployment phasesDirect link to heading(deployment-phases)

The step executes in two phases. The following subsections describe each phase and show sample log lines.

### Phase 1: Parse manifestDirect link to heading(phase-1-parse-manifest)

Harness reads the Azure Container Apps manifest to extract the container app name and validate the configuration.

### Phase 2: Fetch current app stateDirect link to heading(phase-2-fetch-current-app-state)

Harness retrieves the current state of the container app from Azure, capturing the traffic configuration and active revisions. This data is stored and made available to the rollback step.
* * *

## Step parametersDirect link to heading(step-parameters)

The following table lists the step parameters:

Parameter

Description

Required

**Name**

Display name for the step

No

**Timeout**

Maximum time allowed for the step to complete \(default: `10m`\)

**Skip Traffic Shift**

When enabled, the step does not capture traffic shift data. Typically left disabled \(`false`\) for standard Canary deployments
* * *

## Container configurationDirect link to heading(container-configuration)

The following table lists the container settings for the step:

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

The step outputs rollback data that includes the following:
- **Container app name**: The name of the Azure Container App
- **Current revisions**: List of active revisions with their traffic weights
- **Traffic configuration**: Complete traffic distribution across revisions
- **Managed environment**: The managed environment where the app is deployed
- **Resource group and subscription**: Azure resource identifiers

This data is stored in Harness and automatically used by the rollback step if deployment fails.
* * *

## Example log outputDirect link to heading(example-log-output)

The following example shows a successful Prepare Rollback Data run:
* * *

## Usage in pipelineDirect link to heading(usage-in-pipeline)

Place the Prepare Rollback Data step after the Download Manifests step and before the Deploy step in your Azure Container Apps deployment step group.

YAML example
* * *

## Next stepsDirect link to heading(next-steps)
- [Canary deployment](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/canary-deployment.md): Configure a full Canary step group with progressive traffic shifting.
- [Azure Container Apps Deploy](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/deploy-aca.md): Create a new revision after Prepare Rollback Data.
- [Azure Container Apps documentation](https://learn.microsoft.com/en-us/azure/container-apps/): Review Microsoft Azure Container Apps concepts.

| [Previous Download Manifests](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/download-manifests.md) | [Next Azure Container Apps Deploy](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/deploy-aca.md) |

Last updated 1 month ago

Was this helpful?
```
[INFO] Phase 1/2: Parsing manifest
[INFO] Preparing rollback data for container app: aca-aut-test
```
```
[INFO] Phase 2/2: Fetching current app state
[INFO] Current traffic config fetched for app: aca-aut-test
[INFO] Saved traffic configuration for rollback:
[INFO] Revision: aca-aut-test--ojvsl4z, Traffic: 100%
```
```
---------------INPUT PARAMETERS---------------
 - [AZURE_CONTAINER_APPS_STEP_TYPE] Step Type: AzureContainerAppsPrepareRollbackData
 - [AZURE_MANAGED_ENVIRONMENT] Managed Environment: aaakash
 - [AZURE_RESOURCE_GROUP] Azure Resource Group: cdp-automation-test
 - [AZURE_SUBSCRIPTION_ID] Azure Subscription ID: 20d6a917-99fa-4b1b-9b2e-a3d624e9dcf0
 - [AZURE_MANIFEST_FILE_PATH] Manifest File Path: /harness/m1/acaManifest
 - [AZURE_FORCE_TRAFFIC_TO_LATEST] Force Traffic To Latest: false
----------------------------------------------

---------------PARAM VALIDATION---------------
All looks good
----------------------------------------------

[INFO] Setting up authentication
[INFO] Using Azure Public cloud
[INFO] Using Service Principal with Secret authentication
[INFO] Phase 1/2: Parsing manifest
[INFO] Preparing rollback data for container app: aca-aut-test
[INFO] Phase 2/2: Fetching current app state
[INFO] Current traffic config fetched for app: aca-aut-test
[INFO] Saved traffic configuration for rollback:
[INFO] Revision: aca-aut-test--ojvsl4z, Traffic: 100%
[INFO] Azure Container Apps plugin execution successfully completed
```
```
- step:
  type: AzureContainerAppsPrepareRollbackData
  name: Azure_Container_Apps_Prepare_Rollback_Data
  identifier: Azure_Container_Apps_Prepare_Rollback_Data
  spec:
   connectorRef: account.harnessImage
   image: harness/azure-container-apps-plugin:0.0.1-linux-amd64
   imagePullPolicy: Always
   skipTrafficShift: false
   resources:
    limits:
     memory: 512Mi
     cpu: 0.5
  timeout: 10m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Azure Container Apps Prepare Rollback Data step captures the current state of your container app before deployment begins, so Harness can roll back to the previous configuration if deployment fails or issues are detected.