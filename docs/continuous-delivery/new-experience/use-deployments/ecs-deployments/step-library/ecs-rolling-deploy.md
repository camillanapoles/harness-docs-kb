---
title: "ecs-rolling-deploy"
path: /continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-rolling-deploy.md
depth: 5
in_degree: 6
out_degree: 6
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **An ECS service:** Go to [ECS services](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/ecs-services.md) to set up a service with a task definition and artifact source.
- **An ECS infrastructure definition:** Go to [ECS infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/ecs-infrastructure.md) to connect an AWS account and configure authentication.
* * *

## ECS Rolling Deploy step fieldsDirect link to heading(ecs-rolling-deploy-step-fields)

Field

YAML key

Required

Default

Description

**Match Running Instances**

No

`false`

When `true`, Harness sets the new service desired count to match the current running instance count.

**Force New Deployment**

When `true`, forces a new deployment of the service even if the task definition has not changed. Equivalent to the `--force-new-deployment` flag in the AWS CLI.

**Modify Tags**

When `true`, Harness applies tag modifications to the service during deployment.

**Skip App Scaling**

When `true`, Harness skips registering scalable targets and scaling policies during deployment.

### Service configurationDirect link to heading(service-configuration)

Auto-resolved from the service and artifact configuration.

Default value

**Task Definition**

`${{serviceOutput.manifests.ecsTaskDefinition.paths}}`

Path to the task definition file.

**Service Definition**

`${{serviceOutput.manifests.ecsServiceDefinition.paths}}`

Path to the service definition file.

**Scalable Targets**

`${{serviceOutput.manifests.ecsScalableTarget.paths}}`

Path to the scalable target definition.

**Scaling Policies**

`${{serviceOutput.manifests.ecsScalingPolicy.paths}}`

Path to the scaling policy definition.

### Infrastructure configurationDirect link to heading(infrastructure-configuration)

Auto-resolved from the infrastructure definition.

**Connector**

`${{infra.connectorRef}}`

AWS connector from the infrastructure definition.

**Region**

`${{infra.region}}`

AWS region from the infrastructure definition.

**Cluster**

`${{infra.cluster}}`

ECS cluster from the infrastructure definition.

### Other configurationDirect link to heading(other-configuration)

**Steady State Timeout**

`10m`

How long Harness waits for the service to reach steady state.

**Log Level**

`info`

Log verbosity for the step execution.
* * *

## How the ECS Rolling Deploy step worksDirect link to heading(how-the-ecs-rolling-deploy-step-works)

When the step runs, Harness executes the following actions in order:
1. Captures rollback data: the current task definition ARN, service configuration, scalable targets, and scaling policies of the existing service.
2. Registers a new ECS task definition revision from the task definition manifest.
3. If the service exists, updates it with the new task definition and desired count. If the service does not exist \(first deployment\), creates it.
4. Waits for the service to reach steady state.
5. Registers scalable targets and scaling policies from the service manifests, unless **Skip App Scaling** is enabled.
6. Emits the `currService`, `firstDeployment`, and `scalingSkipped` output variables for use by ECS Rolling Rollback.
* * *

## Step outputsDirect link to heading(step-outputs)

The ECS Rolling Deploy step emits the following output variables. The [ECS Rolling Rollback step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-rolling-rollback.md) wires these into its own `with:` inputs.

Output variable

`currService`

The ECS service configuration captured before this deployment ran.

`firstDeployment`

Whether this was the first deployment of the service.

`scalingSkipped`

Whether **Skip App Scaling** was enabled for this deployment.

Reference an output variable as `${{stage.steps.ecsRollingDeployStep.output.outputVariables.currService}}`.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [ECS Rolling Rollback step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-rolling-rollback.md) for the rollback step paired with this step.
- Go to [ECS Canary Deploy step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-canary-deploy.md) to see how this step is used after a canary phase.
- Go to [ECS step library](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library.md) for the full list of available steps.

| [Previous ECS Canary Delete step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-canary-delete.md) | [Next ECS Rolling Rollback step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-rolling-rollback.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The ECS Rolling Deploy step performs an in-place update of an ECS service. It registers a new task definition revision, creates or updates the service, waits for steady state, and applies scalable targets and scaling policies. It is used as the final step in the canary strategy and as the sole deploy step in the rolling strategy.

**Step Template ID:** `ecsRollingDeployStep`

**Step YAML**

Minimal form, uses all defaults:

```
- name: ECS Rolling Deploy
 id: ecsRollingDeployStep
 deploy:
  uses: ecsRollingDeployStep
```
With explicit fields:

```
- name: ECS Rolling Deploy
 id: ecsRollingDeployStep
 deploy:
  uses: ecsRollingDeployStep
  with:
   match_running_instances: false
   force_new_deployment: false
   modify_tags: false
   skip_app_scaling: false
   steady_state_timeout: 10m
   log_level: info
```
**Template version pinning**

You can pin a specific template version with `uses: ecsRollingDeployStep@<version>`, for example `ecsRollingDeployStep@1.0.5`. Omitting the version resolves the latest available template.