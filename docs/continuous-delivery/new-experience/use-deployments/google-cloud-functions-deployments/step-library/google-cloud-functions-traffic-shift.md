---
title: "google-cloud-functions-traffic-shift"
path: /continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library/google-cloud-functions-traffic-shift.md
depth: 5
in_degree: 3
out_degree: 6
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **A Google Cloud Functions service:** Go to [Google Cloud Functions services](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-services.md) to set up a service with a manifest and artifact source.
- **A Google Cloud Functions infrastructure definition:** Go to [Google Cloud Functions infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-infrastructure.md) to connect a Google Cloud account and configure authentication.
* * *

### How the traffic shift step worksDirect link to heading(how-the-traffic-shift-step-works)

When the step runs, Harness executes the following actions in order:
1. Authenticates with Google Cloud using the connector configured on the infrastructure definition.
2. Resolves **Cloud Function Name**, **Target Revision**, and **First Deployment**, typically from a preceding deploy step's output.
3. If **First Deployment** is `true`, skips the traffic shift because there is no previous revision to balance traffic against.
4. Otherwise, shifts **Target Traffic Percent** of traffic on the backing Cloud Run service to **Target Revision**.
5. Saves the resulting traffic split as rollback data for the rollback step.
* * *

### Traffic shift fieldsDirect link to heading(traffic-shift-fields)

The following fields configure which function and revision receive traffic, and how much.

Field

Default

Description

**Cloud Function Name**

`${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.functionName}}`

The function to shift traffic for. Typically resolved from a preceding deploy step's output.

**Target Traffic Percent**

—

The percentage of traffic to shift to **Target Revision**.

**Target Revision**

`${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.revision}}`

The revision to shift traffic to. Typically resolved from a preceding deploy step's output.

**GCP Connector**

—

The Google Cloud connector used to authenticate and shift traffic. Required.

**GCP Region**

`${{infra.region}}`

The Google Cloud region of the function. Auto-resolved from the infrastructure definition.

**GCP Project**

`${{infra.project}}`

The Google Cloud project of the function. Auto-resolved from the infrastructure definition.

**First Deployment**

`${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.isFirstDeployment}}`

Whether this is the first deployment of the function. When `true`, the step skips the traffic shift. Typically resolved from a preceding deploy step's output.

**Cloud Function State \(legacy\)**

—

The serialized Cloud Function state to shift traffic for. A legacy fallback used only when **Cloud Function Name** is empty.

**Cloud Run Service State \(legacy\)**

—

The serialized backing Cloud Run service state to shift traffic for. A legacy fallback used only when **Cloud Function Name** is empty.

**Command Timeout**

`10m`

Maximum time for the step to complete.

**Log Level**

`info`

Log verbosity for the step execution.

**Advanced and Container sections**

The step template also has collapsible **Advanced** and **Container** sections for additional overrides not covered above.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Google Cloud Functions step library](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library.md) for the full list of available steps.
- Go to [Canary](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/canary.md) to use this step in a managed strategy.

| [Previous Google Cloud Functions Deploy](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library/google-cloud-functions-deploy.md) | [Next Google Cloud Functions Rollback](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library/google-cloud-functions-rollback.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The traffic shift step routes a percentage of traffic to a target revision on a Google Cloud Function's backing Cloud Run service. Use it after a deploy step to progressively shift traffic, or to complete a cutover in a single step.

**Step Template ID:** `googleCloudFunctionTrafficShiftStep`

**Step YAML**

Minimal form:

```
- name: Google Cloud Function Traffic Shift
 id: googleCloudFunctionTrafficShiftStep
 deploy:
  uses: googleCloudFunctionTrafficShiftStep
  with:
   function: ${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.functionName}}
   is_first_deployment: ${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.isFirstDeployment}}
   target_revision: ${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.revision}}
   target_traffic_percent: "100"
```
With explicit overrides:

```
- name: Google Cloud Function Traffic Shift
 id: googleCloudFunctionTrafficShiftStep
 deploy:
  uses: googleCloudFunctionTrafficShiftStep
  with:
   function: ${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.functionName}}
   is_first_deployment: ${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.isFirstDeployment}}
   target_revision: ${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.revision}}
   target_traffic_percent: "10"
   command_timeout: 15m
   log_level: debug
```