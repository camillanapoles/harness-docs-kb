---
title: "blue-green"
path: /continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/blue-green.md
depth: 5
in_degree: 4
out_degree: 5
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Understand how Harness deploys a new function revision out of traffic, then cuts over to it in a single step.
- See how the deploy and traffic shift steps pass data to each other, and how Harness handles it if the deployment fails.
* * *

### Before you beginDirect link to heading(before-you-begin)
- **A Google Cloud Functions service:** Go to [Google Cloud Functions services](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-services.md) to set up a service with a manifest and artifact source.
- **A Google Cloud Functions infrastructure definition:** Go to [Google Cloud Functions infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-infrastructure.md) to connect a Google Cloud account and configure authentication.
* * *

### Blue-green strategy step sequenceDirect link to heading(blue-green-strategy-step-sequence)

When you select **Blue-green**, Harness adds the following steps to your stage execution:
1. **Google Cloud Function Deploy:** Deploys the new function revision with **Skip Traffic** set to `true`, so the revision does not receive traffic yet.
2. **Google Cloud Function Traffic Shift:** Shifts 100% of traffic to the newly deployed revision, using the function name, revision, and first-deployment flag from the deploy step's output.

On rollback, Harness runs the **Google Cloud Function Rollback** step inside a **Google Cloud Function Blue Green Rollback** step group.
* * *

### Configure the Google Cloud Function Deploy stepDirect link to heading(configure-the-google-cloud-function-deploy-step)

For the blue-green strategy, the deploy step sets **Skip Traffic** to `true` so the new revision does not receive traffic until the traffic shift step runs.

Field

Default

Description

**Skip Traffic**

`false`

When `true`, the deployed revision does not receive traffic until a separate traffic shift step runs. Blue-green sets this to `true`.

**Command Timeout**

`10m`

Maximum time for the step to complete.

**Log Level**

`info`

Log verbosity for the step execution.
* * *

### Configure the Google Cloud Function Traffic Shift stepDirect link to heading(configure-the-google-cloud-function-traffic-shift-step)

The traffic shift step reads the function name, revision, and first-deployment flag from the deploy step's output, and shifts the specified percentage of traffic to that revision. Blue-green shifts 100% of traffic in a single cutover.

**Cloud Function Name**

`${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.functionName}}`

The function to shift traffic for. Automatically resolved from the deploy step output.

**First Deployment**

`${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.isFirstDeployment}}`

Whether this is the first deployment of the function. When `true`, the step skips the traffic shift. Automatically resolved from the deploy step output.

**Target Revision**

`${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.revision}}`

The revision to shift traffic to. Automatically resolved from the deploy step output.

**Target Traffic Percent**

—

The percentage of traffic to shift to the target revision. Blue-green sets this to `100`.
* * *

### Rollback behaviorDirect link to heading(rollback-behavior)

When the stage failure strategy triggers rollback, the **Google Cloud Function Rollback** step inside the **Google Cloud Function Blue Green Rollback** step group runs automatically.

The rollback step receives the following inputs:

Value

`${{rollback.data.FUNCTION_NAME}}`

The function to roll back.

**Previous Traffic Split**

`${{rollback.data.ACTIVE_CLOUD_RUN_REVISIONS}}`

The revisions that were active before the deployment. Used to restore traffic during rollback.

**Gen 2 functions run on a backing Cloud Run service**

Google Cloud Functions Gen 2 deploys each function as a Cloud Run service. The deploy and traffic shift steps read and modify this backing service directly, which is why rollback data stores Cloud Run revisions.

Rollback behavior differs by deployment history:
- **Subsequent deployments:** Harness restores the previous serving traffic split on the backing Cloud Run service. **Previous Traffic Split** holds the revision and traffic percentage that were active before the deployment, and the rollback step applies that split back to the service.
- **First deployment:** There is no previous revision to restore traffic to, so **Previous Traffic Split** has nothing to roll back to.

**First-deployment rollback behavior is unconfirmed**

The exact outcome of a rollback on a function's first deployment, such as whether Harness leaves the new revision in place, routes it to zero traffic, or deletes it, has not been verified against a real execution log. Verify this against your own environment before relying on it.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Basic](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/basic.md) for a single-phase deployment without a traffic cutover.
- Go to [Canary](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/canary.md) for a progressively rolled out deployment.
- Go to [Blank canvas](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/blank-canvas.md) to compose steps manually.

| [Previous Canary deployment](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/canary.md) | [Next Blank canvas deployment](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/blank-canvas.md) |

Last updated 7 days ago

Was this helpful?
```
- name: Deploy Google Cloud Function
 id: Deploy_Google_Cloud_Function
 service:
  type: google-cloud-functions
  items:
  - <service-id>
 environment:
  items:
  - id: <environment-id>
   deploy-to: <infrastructure-id>
 runtime: cloud
 steps:
 - name: Google Cloud Function Deploy
  id: googleCloudFunctionDeployStep
  template:
   uses: googleCloudFunctionDeployStep
   with:
    skip_traffic: true
 - name: Google Cloud Function Traffic Shift
  id: googleCloudFunctionTrafficShiftStep
  template:
   uses: googleCloudFunctionTrafficShiftStep
   with:
    function: ${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.functionName}}
    is_first_deployment: ${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.isFirstDeployment}}
    target_revision: ${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.revision}}
    target_traffic_percent: "100"
 rollback:
 - group:
   steps:
   - name: Google Cloud Function Rollback
    id: googleCloudFunctionRollbackStep
    template:
     uses: googleCloudFunctionRollbackStep
     with:
      function_name: ${{rollback.data.FUNCTION_NAME}}
      active_cloud_run_revisions: ${{rollback.data.ACTIVE_CLOUD_RUN_REVISIONS}}
  id: googleCloudFunctionBlueGreenRollback
  name: Google Cloud Function Blue Green Rollback
 on-failure:
  errors: all
  action: stage-rollback
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Blue-green deployment deploys a new function revision without traffic, then shifts all traffic to it in a single cutover. Use this strategy when you want the new revision fully deployed and verified before it serves any traffic.

**Stage YAML**

A minimal blue-green stage looks like this.

This example runs on a delegate and deploys to every infrastructure definition in the environment:

```
- name: Deploy Google Cloud Function
 id: Deploy_Google_Cloud_Function
 service:
  type: google-cloud-functions
  items:
  - <service-id>
 environment:
  items:
  - id: <environment-id>
   all-infra: true
   deploy-to: all
 runtime: delegate
 steps:
 - name: Google Cloud Function Deploy
  id: googleCloudFunctionDeployStep
  template:
   uses: googleCloudFunctionDeployStep
   with:
    skip_traffic: true
 - name: Google Cloud Function Traffic Shift
  id: googleCloudFunctionTrafficShiftStep
  template:
   uses: googleCloudFunctionTrafficShiftStep
   with:
    function: ${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.functionName}}
    is_first_deployment: ${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.isFirstDeployment}}
    target_revision: ${{stage.steps.googleCloudFunctionDeployStep.output.outputVariables.revision}}
    target_traffic_percent: "100"
 rollback:
 - group:
   steps:
   - name: Google Cloud Function Rollback
    id: googleCloudFunctionRollbackStep
    template:
     uses: googleCloudFunctionRollbackStep
     with:
      function_name: ${{rollback.data.FUNCTION_NAME}}
      active_cloud_run_revisions: ${{rollback.data.ACTIVE_CLOUD_RUN_REVISIONS}}
  id: googleCloudFunctionBlueGreenRollback
  name: Google Cloud Function Blue Green Rollback
 on-failure:
  errors: all
  action: stage-rollback
```
This example runs on Harness Cloud and deploys to a single, specific infrastructure definition: