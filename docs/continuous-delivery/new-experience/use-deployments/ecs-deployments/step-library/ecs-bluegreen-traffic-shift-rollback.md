---
title: "ecs-bluegreen-traffic-shift-rollback"
path: /continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-bluegreen-traffic-shift-rollback.md
depth: 5
in_degree: 4
out_degree: 6
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- **An ECS service:** Go to [ECS services](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/ecs-services.md) to set up a service with a task definition and artifact source.
- **An ECS infrastructure definition:** Go to [ECS infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/ecs-infrastructure.md) to connect an AWS account and configure authentication.
* * *

**Fields are optional and auto-resolve**

The **Traffic Shift Data** field is optional. When the `with:` block is omitted entirely, Harness auto-resolves the forward configuration to restore using a `${{rollback.data.*}}` expression, which reflects the state Harness persisted from the stage's last successful deployment, not a value from the current run.
* * *

## ECS BlueGreen Traffic Shift Rollback step fieldsDirect link to heading(ecs-bluegreen-traffic-shift-rollback-step-fields)

Field

YAML key

Value

Description

**Traffic Shift Data**

`${{rollback.data.TRAFFIC_SHIFT_DATA}}`

The forward configuration captured before the traffic shift, used to restore the listener rule's prior traffic distribution.

### Other configurationDirect link to heading(other-configuration)

Default

**Steady State Timeout**

`10m`

How long Harness waits for the service to reach steady state after traffic is restored.

**Log Level**

`info`

Log verbosity for the step execution.

### Infrastructure configurationDirect link to heading(infrastructure-configuration)

These fields are derived from the infrastructure definition. Harness resolves them automatically.

Default value

**Connector**

`${{infra.connectorRef}}`

The AWS connector from the infrastructure definition.

**Region**

`${{infra.region}}`

The AWS region from the infrastructure definition.

**Cluster**

`${{infra.cluster}}`

The ECS cluster name from the infrastructure definition.
* * *

## How the ECS BlueGreen Traffic Shift Rollback step worksDirect link to heading(how-the-ecs-bluegreen-traffic-shift-rollback-step-works)

When the step runs, Harness updates the ALB listener \(or listener rule\) to reapply the forward configuration captured before the traffic shift, returning traffic to its prior distribution. Harness then waits for the service to reach steady state, up to **Steady State Timeout**.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [ECS BlueGreen Traffic Shift step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-bluegreen-traffic-shift.md) for the deploy step that this step rolls back.
- Go to [ECS BlueGreen Deploy step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-bluegreen-deploy.md) for the first step in the traffic shift variant.
- Go to [ECS step library](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library.md) for the full list of available steps.

| [Previous ECS BlueGreen Traffic Shift step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-bluegreen-traffic-shift.md) | [Next ECS Run Task step](../../../../../continuous-delivery/new-experience/use-deployments/ecs-deployments/step-library/ecs-run-task.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The ECS BlueGreen Traffic Shift Rollback step runs automatically in the rollback section when the stage failure strategy triggers after the traffic shift variant. It restores the ALB listener's forward configuration to what it was before the traffic shift, using `${{rollback.data.*}}` expressions that reflect the state Harness persisted from the stage's last successful deployment, not output variables from the current run.

**Step Template ID:** `ecsBluegreenTrafficShiftRollbackStep`

**Step YAML**

With explicit override:

```
- name: rollback
 id: rollback
 deploy:
  uses: ecsBluegreenTrafficShiftRollbackStep
  with:
   steady_state_timeout: 10m
   traffic_shift_data: ${{rollback.data.TRAFFIC_SHIFT_DATA}}
   connector: ${{infra.connectorRef}}
   region: ${{infra.region}}
   cluster: ${{infra.cluster}}
   log_level: info
```
Minimal form, relying on auto-resolved rollback state:

```
- name: ECS BlueGreen Traffic Shift Rollback
 id: ecsBluegreenTrafficShiftRollbackStep
 deploy:
  uses: ecsBluegreenTrafficShiftRollbackStep
```