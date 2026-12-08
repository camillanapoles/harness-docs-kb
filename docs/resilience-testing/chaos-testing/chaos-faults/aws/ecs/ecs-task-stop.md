---
title: "ecs-task-stop"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-stop.md
depth: 5
in_degree: 7
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Replica failover:** When a percentage of replicas is stopped, do remaining tasks absorb the traffic without dropping requests?
- **Service recovery time:** How long does the service controller take to bring the desired count back, and does the deployment ever stall?
- **Load balancer rotation:** Does the target group remove stopped tasks quickly enough, and does it register replacement tasks cleanly?
- **Sidecar dependencies:** For tasks with sidecars \(Envoy, log shippers, etc.\), do the sidecars in surviving tasks remain healthy when peer tasks disappear?
- **Connection draining:** Does the ECS `stopTimeout` and `SIGTERM` handling give the application enough time to drain long-lived connections?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS cluster and service:** `CLUSTER_NAME` exists in `REGION`. Either `SERVICE_NAME` is set \(so the fault stops a percentage of the service's tasks\), or `TASK_REPLICA_IDS` is set \(so the fault stops those exact task IDs\).

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.
- `ecs:ListTasks` and `ecs:DescribeTasks` are used to enumerate candidate task IDs from `SERVICE_NAME` or to validate the explicit IDs in `TASK_REPLICA_IDS`.
- `ecs:StopTask` drives the fault.
- `ecs:DescribeServices` and `ecs:DescribeClusters` are used to validate the target and \(optionally\) to confirm desired count is restored.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS task stop to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`CLUSTER_NAME`

Name of the target ECS cluster.

`REGION`

AWS region that hosts the ECS cluster \(for example `us-east-1`\).

**Targeting**

`SERVICE_NAME`

Name of the target ECS service. When set \(and `TASK_REPLICA_IDS` is empty\), the fault selects `TASK_REPLICA_AFFECTED_PERC` of the service's running tasks.

`""`

`TASK_REPLICA_IDS`

Comma-separated list of explicit ECS task IDs to stop \(overrides `SERVICE_NAME` and percentage selection\).

`0`

`TASK_REPLICA_AFFECTED_PERC`

Percentage of the service's running tasks to stop when `SERVICE_NAME` is set. `0` corresponds to one task.

`100`

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`CHAOS_INTERVAL`

Delay in seconds between successive stop iterations when running for more than one cycle.

`SEQUENCE`

Order in which multiple tasks are stopped: `parallel` stops all selected tasks at once; `serial` stops them one at a time.

`parallel`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials. Leave empty to use the base credentials directly.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault resolves the target task list from `TASK_REPLICA_IDS` or `SERVICE_NAME` \+ `TASK_REPLICA_AFFECTED_PERC`, calls `StopTask` on every selected task in `CLUSTER_NAME` / `REGION`, then waits for `TOTAL_CHAOS_DURATION` seconds before letting the service controller restore the desired count.
- Selected tasks transition from `RUNNING` to `DEPROVISIONING` to `STOPPED` within seconds of the stop call. The `SIGTERM` and `stopTimeout` from the task definition are honoured, so well-behaved applications get the chance to drain.
- Targets in the load balancer target group for those tasks are marked unhealthy and removed from rotation.
- For service-managed tasks, the ECS service controller observes that running count is below desired count and launches replacements according to the deployment configuration.
- For standalone tasks \(started with `run-task`\), no replacement is launched; the running task count for the workload remains reduced after the fault.
- Customer requests in flight to a stopped task either drain via `SIGTERM` or are reset, depending on the application.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against the service endpoint to detect downtime and measure recovery time.
- **Running task count:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ecs_running_task_count` to confirm desired count is restored.
- **Target group health:** Use a Prometheus probe on `aws_applicationelb_healthy_host_count` to confirm replacement tasks register cleanly.
- **Task lifecycle:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `aws ecs describe-tasks` and asserts the expected task ARN set at each phase.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm tasks are stopped and the service recovers:
1. List running tasks for the service.
The running task count should drop by `TASK_REPLICA_AFFECTED_PERC` during the fault and return to normal afterwards.
2. Inspect individual task state.
Stopped tasks should report `STOPPED` with a stop reason; replacement tasks should appear with new ARNs.
3. Check service deployment status.
The deployment should reach `runningCount == desiredCount` once recovery is complete.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its own change when it ends, but not everything it disrupted. Observe the following cases:
- **End of duration:** The fault stops driving and the ECS service controller restores desired count on its own schedule.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels any pending iterations; tasks that have already been stopped are not restored by the fault \(the service controller restores them as usual\).
- **Manual recovery:** For standalone tasks \(no service\), restart them with `aws ecs run-task` and the appropriate task definition.
- **Workload recovery:** Long-lived TCP connections that were dropped during the outage need to be re-established by the caller. Sticky sessions tied to a specific task IP are broken.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Standalone tasks are not replaced:** Only service-managed tasks are replaced; tasks started with `run-task` stay stopped after the fault.
- **No fine-grained selection beyond service:** Selection is by service or explicit ID; you cannot target tasks by tag or by container instance in the fault. Use placement-constraint-aware patterns or `TASK_REPLICA_IDS` for finer control.
- **Deployment in progress:** If a deployment is in progress, the fault counts tasks at the moment of execution; behaviour during ongoing deployments is harder to reason about.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
- **stopTimeout is honoured:** Stopping tasks is not instant; high `stopTimeout` values in the task definition can cause the fault to take longer to fully drain replicas than `TOTAL_CHAOS_DURATION` suggests.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS task stop fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ECS permissions in the target region. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ecs:ListTasks`, `ecs:DescribeTasks`, `ecs:StopTask`, `ecs:DescribeServices`, and `ecs:DescribeClusters`. When using `ASSUME_ROLE_ARN`, also confirm the source identity is trusted to assume the role. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

ECS task stop reports no tasks were selected

The fault could not find any candidate tasks. The most common causes are: `SERVICE_NAME` does not exist in `CLUSTER_NAME`; the service currently has zero running tasks; `TASK_REPLICA_IDS` were provided but the IDs are stale \(already `STOPPED`\); or `TASK_REPLICA_AFFECTED_PERC=0` with no specific IDs. Verify with `aws ecs list-tasks --service-name <service>` and re-run.

ECS service did not reschedule tasks after ECS task stop

The most common causes are: the affected tasks were standalone \(not service-managed\) and therefore are not rescheduled automatically; the service has `maximumPercent` set such that the replacement count is constrained; the cluster does not have enough free capacity \(CPU/memory reservation\) to schedule replacements; or task placement constraints prevent rescheduling. Inspect `aws ecs describe-services` for events and adjust capacity or constraints accordingly.

Customer requests are dropped instead of drained when tasks are stopped

The application is not handling `SIGTERM` gracefully or the task definition's `stopTimeout` is too short. Increase `stopTimeout` in the task definition to at least the longest request duration plus a buffer, and ensure the application begins draining \(closing keep-alive connections, refusing new requests\) on `SIGTERM`. Also confirm the load balancer's deregistration delay is long enough for in-flight requests.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS task scale](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-scale.md): Scale a service's desired count up or down to test capacity changes.
- [ECS instance stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-instance-stop.md): Stop the underlying container instance instead of individual tasks.
- [ECS container CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-cpu-hog.md): Stress the CPU inside a running task without stopping it.

| [Previous ECS Task Scale](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-scale.md) | [Next ECS Update Container Resource Limit](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-resource-limit.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ecs:DescribeClusters",
    "ecs:DescribeServices",
    "ecs:DescribeTasks",
    "ecs:ListTasks",
    "ecs:StopTask"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ecs list-tasks \

 --cluster <cluster> \

 --service-name <service> \

 --desired-status RUNNING \

 --region <region>
```
```bash
aws ecs describe-tasks \

 --tasks <task-arn> \

 --query "tasks[].[taskArn,lastStatus,stoppedReason]"
```
```bash
aws ecs describe-services \

 --services <service> \

 --query "services[].deployments"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS task stop stops a configurable percentage of running ECS tasks \(selected by explicit task IDs or by `SERVICE_NAME`\) for a configurable duration. Stopped tasks transition to `STOPPED` immediately and the ECS service controller \(for service-managed tasks\) launches replacements to restore the desired count. Standalone tasks started with `run-task` are not replaced.

Use ECS task stop to test how an ECS service behaves when individual task replicas disappear: whether traffic reroutes to healthy replicas, whether the deployment reaches steady state again within the recovery SLA, and whether dependent services \(caches, databases, sidecars\) survive the partial outage.

Property

Value

**Fault ID**

`ecs-task-stop`

**Target**

ECS tasks

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Partial. ECS replaces stopped tasks that a service manages; standalone tasks are not replaced.