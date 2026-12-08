---
title: "traffic-shift"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/traffic-shift.md
depth: 6
in_degree: 4
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to meet the for the Traffic Shift step
- How the step
- How to configure and
- How to design a Canary sequence
* * *

## Before you beginDirect link to heading(before-you-begin)

Confirm the following before you add the Traffic Shift step:
- **Container Step Group**: Add this step inside a Container Step Group. The step runs as a containerized task and needs the container infrastructure from the step group.
- **Download Manifests**: Add a Download Manifests step before Traffic Shift to fetch the required manifest files. Go to [Download Manifests](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/download-manifests.md) to configure that step.
- **Deploy step**: An Azure Container Apps Deploy step must run before this step to create the new revision. Go to [Azure Container Apps Deploy](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/deploy-aca.md) to configure Deploy with **Skip Traffic Shift** enabled for Canary flows.
- **Canary context**: Go to [Canary deployment](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/canary-deployment.md) to configure the full step group.
* * *

## What this step doesDirect link to heading(what-this-step-does)

The Azure Container Apps Traffic Shift step performs the following operations:
1. **Parses inputs**: Reads the manifest and traffic configuration to determine target revisions and traffic weights.
2. **Activates required revisions**: Ensures all revisions that should receive traffic are active and sets the active revisions mode to `Multiple` if needed.
3. **Applies traffic shift**: Updates the Azure Container App traffic configuration to distribute traffic according to specified weights.
4. **Finalizes outputs**: Waits for the deployment to stabilize and outputs current revision status and traffic distribution.

This step enables progressive traffic shifting by letting you control how traffic is distributed across revisions. You can add multiple traffic shift steps to increase traffic to the new revision while monitoring application health and performance.
* * *

## Deployment phasesDirect link to heading(deployment-phases)

The step executes in four phases. The following subsections describe each phase and show sample log lines.

### Phase 1: Parse inputsDirect link to heading(phase-1-parse-inputs)

Harness reads the traffic configuration and resolves revision aliases to actual revision names:
- `latest`: The newest created revision
- `secondlatest`: The previous revision relative to `latest`

You can also specify exact revision names instead of using aliases.

### Phase 2: Activate required revisionsDirect link to heading(phase-2-activate-required-revisions)

Harness ensures that all revisions specified in the traffic configuration are active. If multiple revisions need to receive traffic, the step sets the active revisions mode to `Multiple` \(required for traffic splitting in Azure Container Apps\).

### Phase 3: Apply traffic shiftDirect link to heading(phase-3-apply-traffic-shift)

Harness updates the traffic configuration in Azure Container Apps to match your specified distribution. Traffic is split according to the weights you configured, and optional tags can be assigned to revisions for testing specific versions.

### Phase 4: Finalize outputsDirect link to heading(phase-4-finalize-outputs)

Harness waits for the traffic shift to stabilize \(typically 1 minute\) and then outputs the current state, including revision status, replica counts, traffic distribution, and instance details.
* * *

## Step parametersDirect link to heading(step-parameters)

Configure how traffic is distributed and the common step settings described below.

### Revision traffic detailsDirect link to heading(revision-traffic-details)

This section defines how traffic should be distributed across revisions. You can add multiple entries to split traffic between different revisions.

Parameter

Description

Required

**Revision Name**

The name of the revision that should receive traffic. Use `latest` for the most recent revision, `secondlatest` for the second most recent, or specify an exact revision name.

Yes

**Traffic Value**

The percentage of traffic this revision should receive \(0-100\). The sum of all traffic values must equal 100.

**Tag** \(optional\)

A tag assigned to this revision for testing. You can use tags to route requests to specific revisions for testing purposes via revision-specific URLs.

No

### Additional parametersDirect link to heading(additional-parameters)

The following table lists additional step parameters.

**Name**

Display name for the step

**Timeout**

Maximum time allowed for the step to complete \(default: `30m`\)

**Skip Traffic Shift**

When enabled, the step skips traffic shifting. Typically left disabled \(`false`\) for standard Canary deployments.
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

## Revision aliasesDirect link to heading(revision-aliases)

To make traffic shifting easier to maintain, you can use revision aliases instead of hardcoding revision names:
- `latest`: References the newest created revision \(typically the new version you just deployed\)
- `secondlatest`: References the previous revision relative to `latest` \(typically the prior version\)

These aliases are resolved dynamically at runtime, so your pipeline configuration remains valid across multiple deployments without requiring updates.

The following YAML shows alias usage:
* * *

## Progressive traffic shiftingDirect link to heading(progressive-traffic-shifting)

For safe Canary deployments, add multiple traffic shift steps with increasing traffic percentages. This lets you validate the new revision at each traffic level before increasing exposure.

The following example shows a phased rollout:
1. **Traffic Shift 1**: 20% to latest \(new\), 80% to secondlatest \(old\)
  - Initial validation with minimal risk
  - Monitor error rates and performance metrics
2. **Traffic Shift 2**: 70% to latest, 30% to secondlatest
  - Increase exposure after validation
  - Continue monitoring application health
3. **Traffic Shift 3**: 100% to latest
  - Full cutover to the new revision
  - Old revision can be deactivated

Between each traffic shift step, you can add:
- Manual approval steps for controlled progression
- Verification steps to check application metrics
- Custom scripts to validate specific functionality
- Wait steps to allow metrics to stabilize
* * *

## Example log outputDirect link to heading(example-log-output)

The following examples show logs from progressive traffic shift steps.

### Traffic Shift step at 20% / 80%Direct link to heading(traffic-shift-step-at-20-80)

### Traffic Shift step at 70% / 30%Direct link to heading(traffic-shift-step-at-70-30)
* * *

## Usage in pipelineDirect link to heading(usage-in-pipeline)

Place the Azure Container Apps Traffic Shift step after the Deploy step in your deployment step group. You can add multiple traffic shift steps to create a progressive rollout.

YAML example: single traffic shift \(100%\)YAML example: progressive traffic shift \(20% / 80%\)
* * *

## Next stepsDirect link to heading(next-steps)
- [Canary deployment](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/canary-deployment.md): Configure a full Canary step group with progressive traffic shifting.
- [Azure Container Apps Deploy](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/deploy-aca.md): Create the new revision before shifting traffic.
- [Traffic splitting in Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/revisions-manage#traffic-splitting): Review Microsoft traffic splitting concepts.
- [Azure Container Apps documentation](https://learn.microsoft.com/en-us/azure/container-apps/): Review Microsoft Azure Container Apps concepts.

| [Previous Azure Container Apps Deploy](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/deploy-aca.md) | [Next Azure Container Apps Rollback](../../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/azure/azure-container-apps/step-references/rollback.md) |

Last updated 6 days ago

Was this helpful?
```
[INFO] Phase 1/4: Parsing inputs
[INFO] Shifting traffic for app: aca-aut-test
[INFO] Resolved alias "latest" → revision "aca-aut-test--0000001"
[INFO] Resolved alias "secondlatest" → revision "aca-aut-test--ojvsl4z"
```
```
[INFO] Phase 2/4: Activating required revisions
[INFO] Setting active revisions mode: Multiple
[INFO] Setting active revisions mode to Multiple completed (took 16s)
[INFO] Ensuring revision aca-aut-test--0000001 is active
[INFO] Ensuring revision aca-aut-test--ojvsl4z is active
```
```
[INFO] Phase 3/4: Applying traffic shift
[INFO] Target traffic configuration:
[INFO] Revision: aca-aut-test--0000001, Traffic: 20%, Label: label1
[INFO] Revision: aca-aut-test--ojvsl4z, Traffic: 80%, Label: label2
[INFO] Updating traffic configuration completed (took 16s)
[INFO] Traffic shift completed for app: aca-aut-test
```
```
[INFO] Phase 4/4: Finalizing outputs
[INFO] Waiting 1 minute for deployment to stabilise...
[INFO] Revisions:
[INFO] Revision: aca-aut-test--ojvsl4z, Status: Running, Replicas: 1, Traffic: 80%, Label: label2
[INFO] Revision: aca-aut-test--0000001, Status: Running, Replicas: 1, Traffic: 20%, Label: label1
[INFO] Instances:
[INFO] Instance: aca-aut-test--ojvsl4z-6dc55779cc-jbqk8, Revision: aca-aut-test--ojvsl4z, Status: Running
[INFO] Instance: aca-aut-test--0000001-7c7fd9f49c-bpfcb, Revision: aca-aut-test--0000001, Status: Running
```
```
trafficShiftDetails:
 - revisionName: latest
  trafficValue: 20
  tag: canary
 - revisionName: secondlatest
  trafficValue: 80
  tag: stable
```
```
---------------INPUT PARAMETERS---------------
 - [AZURE_CONTAINER_APPS_STEP_TYPE] Step Type: AzureContainerAppsTrafficShift
 - [AZURE_TRAFFIC_CONFIG] Traffic Config: ******
 - [AZURE_MANAGED_ENVIRONMENT] Managed Environment: aaakash
 - [AZURE_RESOURCE_GROUP] Azure Resource Group: cdp-automation-test
 - [AZURE_SUBSCRIPTION_ID] Azure Subscription ID: 20d6a917-99fa-4b1b-9b2e-a3d624e9dcf0
 - [AZURE_MANIFEST_FILE_PATH] Manifest File Path: /harness/m1/acaManifest
 - [AZURE_FORCE_TRAFFIC_TO_LATEST] Force Traffic To Latest: false
 - [TIMEOUT] Timeout: 30m
----------------------------------------------

---------------PARAM VALIDATION---------------
All looks good
----------------------------------------------

[INFO] Setting up authentication
[INFO] Using Azure Public cloud
[INFO] Using Service Principal with Secret authentication
[INFO] Phase 1/4: Parsing inputs
[INFO] Shifting traffic for app: aca-aut-test
[INFO] Resolved alias "latest" → revision "aca-aut-test--0000001"
[INFO] Resolved alias "secondlatest" → revision "aca-aut-test--ojvsl4z"
[INFO] Phase 2/4: Activating required revisions
[INFO] Setting active revisions mode: Multiple
[INFO] Setting active revisions mode to Multiple completed (took 16s)
[INFO] Ensuring revision aca-aut-test--0000001 is active
[INFO] Ensuring revision aca-aut-test--ojvsl4z is active
[INFO] Phase 3/4: Applying traffic shift
[INFO] Target traffic configuration:
[INFO] Revision: aca-aut-test--0000001, Traffic: 20%, Label: label1
[INFO] Revision: aca-aut-test--ojvsl4z, Traffic: 80%, Label: label2
[INFO] Updating traffic configuration completed (took 16s)
[INFO] Traffic shift completed for app: aca-aut-test
[INFO] Phase 4/4: Finalizing outputs
[INFO] Waiting 1 minute for deployment to stabilise...
[INFO] Revisions:
[INFO] Revision: aca-aut-test--ojvsl4z, Status: Running, Replicas: 1, Traffic: 80%, Label: label2
[INFO] Revision: aca-aut-test--0000001, Status: Running, Replicas: 1, Traffic: 20%, Label: label1
[INFO] Instances:
[INFO] Instance: aca-aut-test--ojvsl4z-6dc55779cc-jbqk8, Revision: aca-aut-test--ojvsl4z, Status: Running
[INFO] Instance: aca-aut-test--0000001-7c7fd9f49c-bpfcb, Revision: aca-aut-test--0000001, Status: Running
[INFO] Azure Container Apps plugin execution successfully completed
```
```
[INFO] Phase 1/4: Parsing inputs
[INFO] Shifting traffic for app: aca-aut-test
[INFO] Resolved alias "latest" → revision "aca-aut-test--0000001"
[INFO] Resolved alias "secondlatest" → revision "aca-aut-test--ojvsl4z"
[INFO] Phase 2/4: Activating required revisions
[INFO] Setting active revisions mode: Multiple
[INFO] Setting active revisions mode to Multiple completed (took 16s)
[INFO] Ensuring revision aca-aut-test--0000001 is active
[INFO] Ensuring revision aca-aut-test--ojvsl4z is active
[INFO] Phase 3/4: Applying traffic shift
[INFO] Target traffic configuration:
[INFO] Revision: aca-aut-test--0000001, Traffic: 70%, Label: label1
[INFO] Revision: aca-aut-test--ojvsl4z, Traffic: 30%, Label: label2
[INFO] Updating traffic configuration completed (took 16s)
[INFO] Traffic shift completed for app: aca-aut-test
[INFO] Phase 4/4: Finalizing outputs
[INFO] Waiting 1 minute for deployment to stabilise...
[INFO] Revisions:
[INFO] Revision: aca-aut-test--ojvsl4z, Status: Running, Replicas: 1, Traffic: 30%, Label: label2
[INFO] Revision: aca-aut-test--0000001, Status: Running, Replicas: 1, Traffic: 70%, Label: label1
[INFO] Instances:
[INFO] Instance: aca-aut-test--ojvsl4z-6dc55779cc-jbqk8, Revision: aca-aut-test--ojvsl4z, Status: Running
[INFO] Instance: aca-aut-test--0000001-7c7fd9f49c-bpfcb, Revision: aca-aut-test--0000001, Status: Running
[INFO] Azure Container Apps plugin execution successfully completed
```
```
- step:
  type: AzureContainerAppsTrafficShift
  name: Traffic_Shift_100
  identifier: Traffic_Shift_100
  spec:
   trafficShiftDetails:
    - revisionName: latest
     trafficValue: 100
     tag: production
   connectorRef: account.harnessImage
   image: harness/azure-container-apps-plugin:0.0.1-linux-amd64
   imagePullPolicy: Always
   skipTrafficShift: false
   resources:
    limits:
     memory: 512Mi
     cpu: 0.5
  timeout: 30m
```
```
- step:
  type: AzureContainerAppsTrafficShift
  name: Traffic_Shift_20
  identifier: Traffic_Shift_20
  spec:
   trafficShiftDetails:
    - revisionName: latest
     trafficValue: 20
     tag: label1
    - revisionName: secondlatest
     trafficValue: 80
     tag: label2
   connectorRef: account.harnessImage
   image: harness/azure-container-apps-plugin:0.0.1-linux-amd64
   imagePullPolicy: Always
   skipTrafficShift: false
   resources:
    limits:
     memory: 512Mi
     cpu: 0.5
  timeout: 30m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Azure Container Apps Traffic Shift step manages progressive traffic distribution from old revisions to new revisions. Use it for safe Canary deployments with gradual rollout.