---
title: "blank-canvas"
path: /continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/blank-canvas.md
depth: 5
in_degree: 5
out_degree: 6
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Understand why blank canvas starts empty, unlike Basic, Canary, and Blue-green, and when that control is worth the extra setup.
- Find the deploy, traffic shift, and rollback steps you add manually to compose your own sequence.
* * *

### Before you beginDirect link to heading(before-you-begin)
- **A Google Cloud Functions service:** Go to [Google Cloud Functions services](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-services.md) to set up a service with a manifest and artifact source.
- **A Google Cloud Functions infrastructure definition:** Go to [Google Cloud Functions infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-infrastructure.md) to connect a Google Cloud account and configure authentication.
* * *

### Blank canvas strategy step sequenceDirect link to heading(blank-canvas-strategy-step-sequence)

Blank canvas adds no managed steps. Add steps manually from the step library to build a custom execution sequence.

Go to [Google Cloud Functions step library](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library.md) for the full list of available steps and their fields.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Basic](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/basic.md) for a managed, single-phase deployment.
- Go to [Canary](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/canary.md) for a managed, progressively rolled out deployment.
- Go to [Blue-green](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/blue-green.md) for a managed, zero-downtime traffic cutover deployment.

| [Previous Blue-green deployment](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/google-cloud-functions-deployment-strategies/blue-green.md) | [Next Step Library](../../../../../continuous-delivery/new-experience/use-deployments/google-cloud-functions-deployments/step-library.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Blank canvas gives you an empty stage with no managed steps. Use this strategy when none of the managed strategies fit your rollout, and you want full control over which steps run and in what order.

**Stage YAML**

The following example is a stage composed manually from the step library: a deploy step, a traffic shift step, and a rollback step.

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
  deploy:
   uses: googleCloudFunctionDeployStep
   with:
    skip_traffic: true
 - name: Google Cloud Function Traffic Shift
  id: googleCloudFunctionTrafficShiftStep
  deploy:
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
    deploy:
     uses: googleCloudFunctionRollbackStep
     with:
      function_name: ${{rollback.data.FUNCTION_NAME}}
      active_cloud_run_revisions: ${{rollback.data.ACTIVE_CLOUD_RUN_REVISIONS}}
 on-failure:
  errors: all
  action: stage-rollback
```