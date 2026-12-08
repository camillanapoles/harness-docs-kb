---
title: "ecs-scale"
path: /continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-scale.md
depth: 5
in_degree: 3
out_degree: 7
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **An ECS service:** Go to [ECS services](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/ecs-services.md) to set up a service with a task definition and artifact source.
- **An ECS infrastructure definition:** Go to [ECS infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/ecs-infrastructure.md) to connect an AWS account and configure authentication.
* * *

## ECS Scale step fieldsDirect link to heading(ecs-scale-step-fields)

Field

YAML key

Required

Default

Description

**Desired Count**

Yes

—

The target desired count to scale the service to.

### Infrastructure configurationDirect link to heading(infrastructure-configuration)

Auto-resolved from the infrastructure definition.

Default value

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

**Log Level**

`info`

Log verbosity for the step execution.
* * *

## How the ECS Scale step worksDirect link to heading(how-the-ecs-scale-step-works)

When the step runs, Harness executes the following actions in order:
1. Resolves the ECS service to scale from the stage's service configuration, and the cluster, region, and connector from the infrastructure definition.
2. Calls the ECS update-service action to set the service's desired count to the value specified by **Desired Count**, without registering a new task definition revision.
3. Waits for the service to reach steady state at the new desired count.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [ECS Service Setup step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-service-setup.md) for the step that creates the service this step scales.
- Go to [ECS Basic Rollback step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-basic-rollback.md) for the rollback step used alongside this step.
- Go to [ECS step library](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library.md) for the full list of available steps.

| [Previous ECS Run Task step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-run-task.md) | [Next Service](../../../../../continuous-delivery/new-experience/deployment-entities/service.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The ECS Scale step scales an ECS service up or down by changing its desired count, without registering a new task definition revision. Use this step to adjust capacity independently of a deployment, for example to scale a service down ahead of a maintenance window or back up afterward.

**Step Template ID:** `ecsScaleStep`

**Step YAML**

```
- name: ECS Scale
 id: ecsScaleStep
 deploy:
  uses: ecsScaleStep
  with:
   desired_count: 4
   connector: ${{infra.connectorRef}}
   region: ${{infra.region}}
   cluster: ${{infra.cluster}}
   log_level: info
```
**Template version pinning**

You can pin a specific template version with `uses: ecsScaleStep@<version>`, for example `ecsScaleStep@1.0.5`. Omitting the version resolves the latest available template.