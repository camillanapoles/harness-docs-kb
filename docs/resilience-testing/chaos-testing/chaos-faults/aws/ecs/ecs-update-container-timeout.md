---
title: "ecs-update-container-timeout"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-timeout.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Cold-start failures:** When `startTimeout` is shorter than the application's startup time, do tasks fail health checks and get killed, and does the service deployment surface this clearly?
- **Hard drain:** When `stopTimeout` is shorter than in-flight request duration, do clients see resets, and do dependent systems \(queues, databases\) handle the partial commits?
- **Sidecar startup ordering:** Do dependent containers in the task \(proxies, log shippers\) survive a shorter `startTimeout`, or do they cause the task to fail entirely?
- **Deployment safety:** Does the deployment circuit breaker catch repeated start failures and roll back automatically?
- **Recovery from configuration drift:** If someone accidentally lowered the timeouts in production, would alarms catch it, and is the fix simple?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS service:** `SERVICE_NAME` exists in `CLUSTER_NAME` within `REGION` and has at least one running task.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS update container timeout to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`CLUSTER_NAME`

Name of the target ECS cluster.

`SERVICE_NAME`

Name of the target ECS service.

`REGION`

AWS region that hosts the ECS cluster \(for example `us-east-1`\).

**Chaos**

`START_TIMEOUT`

Container `startTimeout` \(in seconds\) to apply during the chaos window. ECS kills the task if any container does not reach `HEALTHY` within this window.

`30`

`STOP_TIMEOUT`

Container `stopTimeout` \(in seconds\) to apply during the chaos window. ECS waits this long after `SIGTERM` before sending `SIGKILL`.

`TASK_REPLICA_AFFECTED_PERC`

Percentage of task replicas to affect through the deployment.

`100`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The service runs on the chaos revision for this period.

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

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

The fault reads the current task definition for `SERVICE_NAME`, registers a new revision with each container's `startTimeout` and `stopTimeout` set to `START_TIMEOUT` and `STOP_TIMEOUT`, updates the service to that revision, waits for `TOTAL_CHAOS_DURATION` seconds, then restores the original revision and deregisters the chaos revision.
- A new task definition revision is registered with the chaos timeouts.
- The service deploys new tasks on the chaos revision; old tasks drain according to the deployment configuration. If `STOP_TIMEOUT` is shorter than the old `stopTimeout`, the draining is harsher.
- New tasks that cannot reach `HEALTHY` within `START_TIMEOUT` are killed by ECS; the service deployment may stall or roll back.
- Stopping tasks receive `SIGTERM`, get `STOP_TIMEOUT` seconds to drain, then receive `SIGKILL`. Long-lived requests in flight may be reset.
- ECS service events show "task did not transition to RUNNING state in time" and "task started" / "task stopped" cycles.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against the service endpoint to detect downtime during the chaos window.
- **Task start failures:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ecs_pending_task_count` to detect a build-up of failed start attempts.
- **Deployment status:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `aws ecs describe-services --query "services[].deployments"` and asserts the deployment circuit breaker fires when `START_TIMEOUT` is too short.
- **Request resets:** Use a Prometheus probe on application-level error counters \(HTTP 499/502, custom client-reset counters\) to detect aggressive drains.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the timeouts change and then restore:
1. Inspect the active task definition.
During the fault these should equal `START_TIMEOUT` and `STOP_TIMEOUT`. After recovery they should return to the original values.
2. Inspect deployment events.
Look for task-start-timeout events during the chaos window if `START_TIMEOUT` is too short.
3. Inspect stopped tasks.
The reason should indicate timeout-driven termination.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod restores the original revision and deregisters the chaos revision.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore-and-deregister cleanup.
- **Manual recovery:** If the fault exits before cleanup, set the service back to the original revision manually with `aws ecs update-service --task-definition <original-arn>`.
- **Workload recovery:** Requests reset during the harsh drain are not replayed by the fault; the client is responsible for retrying.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Fargate platform clamps:** On Fargate, `startTimeout` and `stopTimeout` are bounded by the platform version's maximums; values above the cap are silently clamped.
- **Existing tasks keep original timeouts:** Running tasks are not retroactively retimed; only new tasks scheduled during the chaos window get the new timeouts.
- **Health checks must be defined:** `startTimeout` is enforced only when a container has a `healthCheck` configured. Containers without health checks ignore the value.
- **Single service per experiment:** Use multiple experiments to target multiple services.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS update container timeout deployment never reaches steady state

`START_TIMEOUT` is too short for the application to reach `HEALTHY`. Increase `START_TIMEOUT` \(or temporarily relax the health check command\), or choose a longer value that still constrains startup. If the deployment circuit breaker is enabled, the service will roll back automatically; check `aws ecs describe-services` deployments for rolledback events.

STOP\_TIMEOUT change does not appear to affect drain time

The most common causes are: `STOP_TIMEOUT` is larger than the original `stopTimeout` \(no observable change because the original already gave the app enough time\); the load balancer's deregistration delay is the dominant factor \(set this to a value compatible with `STOP_TIMEOUT`\); or the application exits faster than `STOP_TIMEOUT` when it receives `SIGTERM`. Test with a smaller `STOP_TIMEOUT` and an application that holds open long-lived connections.

Sidecar containers fail to start within START\_TIMEOUT

`START_TIMEOUT` applies to every container in the task. Sidecars with slow startup \(for example Envoy initial xDS sync\) may not become `HEALTHY` within the chaos window even though the main container does. Use a value that respects the slowest sidecar, or remove the sidecar's `healthCheck` so it is not gated by `startTimeout`.

Service is left on the chaos task definition after the experiment

If the experiment was stopped during cleanup, the service may still be on the chaos revision. Roll it back, then deregister the chaos revision:

The original task definition ARN is recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS update container resource limit](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-resource-limit.md): Modify container CPU and memory limits.
- [ECS update task role](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-task-role.md): Swap the task role to test permission failures.
- [ECS task stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-stop.md): Stop specific tasks to force a deployment with the new timeouts.

| [Previous ECS Update Container Resource Limit](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-resource-limit.md) | [Next ECS Update Task Role](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-task-role.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ecs:DescribeServices",
    "ecs:DescribeTaskDefinition",
    "ecs:RegisterTaskDefinition",
    "ecs:DeregisterTaskDefinition",
    "ecs:UpdateService",
    "ecs:ListTasks",
    "ecs:DescribeTasks"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "iam:PassRole"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ecs describe-task-definition \

 --task-definition <active-arn> \

 --region <region> \

 --query "taskDefinition.containerDefinitions[].[name,startTimeout,stopTimeout]"
```
```bash
aws ecs describe-services \

 --cluster <cluster> \

 --services <service> \

 --query "services[].events[0:10]"
```
```bash
aws ecs list-tasks --cluster <cluster> --service-name <service> --desired-status STOPPED --region <region>
aws ecs describe-tasks --cluster <cluster> --tasks <arn> --region <region> \

 --query "tasks[].[stoppedReason,containers[0].reason]"
```
```bash
aws ecs update-service --cluster <cluster> --service <service> --task-definition <original-task-definition-arn>
aws ecs deregister-task-definition --task-definition <chaos-task-definition-arn>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS update container timeout registers a new revision of the target service's task definition with the container `startTimeout` set to `START_TIMEOUT` seconds and `stopTimeout` set to `STOP_TIMEOUT` seconds, updates the service to that revision for a configurable duration, then re-registers and restores the original revision. The chaos timeouts apply to new tasks scheduled during the chaos window: ECS gives them only `START_TIMEOUT` seconds to become healthy, and only `STOP_TIMEOUT` seconds to drain on `SIGTERM` before being killed.

Use ECS update container timeout to test how a workload behaves when ECS does not wait long enough for containers to start \(cold starts, dependency-readiness probes\) or to drain \(in-flight requests, connection close, message commits\), and to validate that your application's startup and shutdown handlers are correctly sized.

Property

Value

**Fault ID**

`ecs-update-container-timeout`

**Target**

ECS services

**Failure type**

Configuration

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault restores the original task definition revision when it ends.