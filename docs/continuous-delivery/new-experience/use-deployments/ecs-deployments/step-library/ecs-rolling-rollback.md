---
title: "ecs-rolling-rollback"
path: /continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-rolling-rollback.md
depth: 5
in_degree: 4
out_degree: 5
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **An ECS service:** Go to [ECS services](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/ecs-services.md) to set up a service with a task definition and artifact source.
- **An ECS infrastructure definition:** Go to [ECS infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/ecs-infrastructure.md) to connect an AWS account and configure authentication.
* * *

**Fields are wired by default**

When Harness generates the default rollback step, it wires **Current Service**, **First Deployment**, and **Skip App Scaling** from the ECS Rolling Deploy step's output variables. Leave this wiring in place unless you have a reason to override it.
* * *

## ECS Rolling Rollback step fieldsDirect link to heading(ecs-rolling-rollback-step-fields)

Field

YAML key

Value

Description

**Current Service**

`curr_service`

`${{stage.steps.ecsRollingDeployStep.output.outputVariables.currService}}`

The ECS service configuration captured by ECS Rolling Deploy before deployment began.

**First Deployment**

`${{stage.steps.ecsRollingDeployStep.output.outputVariables.firstDeployment}}`

Whether the paired ECS Rolling Deploy step was the first deployment of the service.

**Skip App Scaling**

`${{stage.steps.ecsRollingDeployStep.output.outputVariables.scalingSkipped}}`

Whether **Skip App Scaling** was enabled on the paired ECS Rolling Deploy step.

### Other configurationDirect link to heading(other-configuration)

Default

**Modify Tags**

`false`

When `true`, Harness applies tag modifications during rollback.

**Log Level**

`info`

Log verbosity for the step execution.
* * *

## How the ECS Rolling Rollback step worksDirect link to heading(how-the-ecs-rolling-rollback-step-works)

When the step runs, Harness executes the following actions in order:
1. Reads the previous service configuration, deployment history, and scaling state from the **Current Service**, **First Deployment**, and **Skip App Scaling** inputs, wired from ECS Rolling Deploy's output variables.
2. Updates the service to the previous task definition and desired count.
3. Waits for the service to reach steady state.
4. Restores scalable targets and scaling policies to their pre-deployment state, unless **Skip App Scaling** is enabled.

Rollback behavior differs by deployment history:
- **First deployment:** There is no previous service to restore. Harness deletes the service that was created by ECS Rolling Deploy and waits for it to drain.
- **Subsequent deployments:** Harness restores the previous task definition and scaling configuration.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [ECS Rolling Deploy step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-rolling-deploy.md) for the deploy step paired with this rollback.
- Go to [ECS step library](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library.md) for the full list of available steps.

| [Previous ECS Rolling Deploy step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-rolling-deploy.md) | [Next ECS BlueGreen Deploy step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-bluegreen-deploy.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The ECS Rolling Rollback step runs automatically as part of the rollback group when the stage failure strategy triggers. It restores the ECS service to the task definition, desired count, and scaling configuration that were captured by the ECS Rolling Deploy step before deployment began.

**Step Template ID:** `ecsRollingRollbackStep`

**Step YAML**

```
- name: ECS Rolling Rollback
 id: ecsRollingRollbackStep
 deploy:
  uses: ecsRollingRollbackStep
  with:
   curr_service: ${{stage.steps.ecsRollingDeployStep.output.outputVariables.currService}}
   first_deployment: ${{stage.steps.ecsRollingDeployStep.output.outputVariables.firstDeployment}}
   skip_app_scaling: ${{stage.steps.ecsRollingDeployStep.output.outputVariables.scalingSkipped}}
```
**Template version pinning**

You can pin a specific template version with `uses: ecsRollingRollbackStep@<version>`, for example `ecsRollingRollbackStep@1.0.5`. Omitting the version resolves the latest available template.