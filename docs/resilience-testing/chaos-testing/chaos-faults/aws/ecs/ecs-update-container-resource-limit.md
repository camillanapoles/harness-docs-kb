---
title: "ecs-update-container-resource-limit"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-resource-limit.md
depth: 5
in_degree: 8
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **CPU throttling impact:** When CPU is squeezed, does the application throttle gracefully \(request latency rises predictably\), or does it deadlock and stop serving?
- **OOM behaviour:** When memory drops below the working-set size, does the container OOM-kill cleanly and restart, and does the orchestrator launch a replacement?
- **Sidecar interplay:** Do log shippers, proxies, and other sidecars survive when the main container is starved, or do they fail in surprising ways?
- **Autoscaling triggers:** Does an autoscaling alarm on CPU utilization fire as expected when resources shrink, and does it eventually scale out?
- **Capacity-aware scheduling:** For EC2 launch type, does the scheduler find capacity for the new task with the smaller limits, or does it stall?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS service:** `SERVICE_NAME` exists in `CLUSTER_NAME` within `REGION` and has at least one running task.
- **Choose safe limits:** `CPU_LIMIT` and `MEMORY_LIMIT` are at or above the absolute minimums the application needs to start \(otherwise the chaos tasks will fail to start cleanly and the deployment circuit breaker may trip\).

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS update container resource limit to an experiment in Chaos Studio.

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

`CPU_LIMIT`

CPU limit \(in CPU units; 1024 = 1 vCPU\) to apply to each container in the task during the chaos window.

`250`

`MEMORY_LIMIT`

Memory limit \(in MB\) to apply to each container in the task during the chaos window.

`TASK_REPLICA_AFFECTED_PERC`

Percentage of task replicas to affect through the deployment.

`100`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The service runs on the chaos revision for this period.

`30`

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

The fault reads the current task definition for `SERVICE_NAME`, registers a new revision with each container's `cpu` and `memory` set to `CPU_LIMIT` and `MEMORY_LIMIT`, updates the service to that revision, waits for `TOTAL_CHAOS_DURATION` seconds, then restores the original revision and deregisters the chaos revision.
- A new task definition revision is registered with the smaller limits.
- The service deploys new tasks on the chaos revision; old tasks drain according to the deployment configuration.
- New tasks run under tighter CPU and memory caps. The kernel throttles CPU through cgroups; the kubelet/agent OOM-kills processes that exceed memory.
- Application latency and error rates change in proportion to the resource cut.
- ECS service events and CloudWatch metrics \(CPUUtilization, MemoryUtilization\) reflect the new limits.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) against the service endpoint and assert on the percentile latency SLO.
- **OOM kills:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ecs_task_oomkilled` \(if exported\) or on a custom counter incremented when the application receives a non-zero exit code.
- **Resource utilization:** Use a Prometheus probe on `aws_ecs_cpu_utilization` and `aws_ecs_memory_utilization` to confirm utilization rises as the cap shrinks.
- **Autoscaling alarms:** Confirm the expected autoscaling alarms \(CPU above threshold\) fire during the chaos window.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the limits change and then restore:
1. Inspect the active task definition revision.
The active revision should change at the start of the chaos window and return to the original at the end.
2. Inspect container limits.
During the fault each container's `cpu` and `memory` should equal `CPU_LIMIT` and `MEMORY_LIMIT`.
3. Check CloudWatch utilization metrics. In the AWS console, the service's `CPUUtilization` and `MemoryUtilization` metrics should rise during the chaos window as the smaller cap forces higher utilization at the same workload.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod restores the original revision and deregisters the chaos revision.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore-and-deregister cleanup.
- **Manual recovery:** If the fault exits before cleanup, roll the service back manually with `aws ecs update-service --task-definition <original-arn>` and deregister the chaos revision.
- **Workload recovery:** OOM-killed processes restart with the original limits on the new tasks; any data not persisted by the killed process is lost.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Fargate CPU/memory pairings:** Fargate allows only a fixed set of CPU/memory combinations. If the chaos values fall outside that table, registration fails and the fault errors out. Go to [Fargate task size](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-cpu-memory-error.md) to review valid combinations.
- **Existing tasks keep original limits:** Running tasks are not resized in place; only new tasks scheduled during the chaos window get the new limits. Combine with [ECS task stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-stop.md) to force a rollover.
- **Single service per experiment:** Use multiple experiments to target multiple services with different limits.
- `iam:PassRole`**is required:** The chaos infrastructure must be allowed to re-register the task definition with the same task execution role.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS update container resource limit fails with InvalidParameterException task cpu/memory invalid

Fargate enforces a fixed table of valid \(CPU, memory\) pairings at the task level. If the sum of the chaos container limits does not map to a valid task size, registration fails. Choose `CPU_LIMIT` and `MEMORY_LIMIT` values that, when summed across containers, fall on a valid Fargate task size \(for example `512` CPU with `1024` MB memory\). The valid combinations are documented in the AWS Fargate task definition guide.

New tasks OOM-kill immediately after deployment

`MEMORY_LIMIT` is below the application's startup working-set. Either increase `MEMORY_LIMIT` to a value that still constrains but allows startup, or test the OOM path in isolation with a smaller affected percentage so only a fraction of the service crashes at once. Application logs in CloudWatch report the OOM kill as a non-zero exit code on the container.

Application latency increased but no autoscaling triggered

The autoscaling alarm threshold is higher than the utilization the chaos window produces. Either lower the threshold for the test, or choose a smaller `CPU_LIMIT` that drives utilization higher. Also check that the alarm period and evaluation periods are short enough for the alarm to fire within `TOTAL_CHAOS_DURATION`.

Service is left on the chaos task definition after the experiment

If the experiment was stopped during cleanup, the service may still be on the chaos revision. Roll it back, then deregister the chaos revision:

The original task definition ARN is recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS update container timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-timeout.md): Modify container start and stop timeouts.
- [ECS update task role](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-task-role.md): Swap the task role to test permission failures.
- [ECS container CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-cpu-hog.md): Stress CPU inside running containers without changing limits.

| [Previous ECS Task Stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-stop.md) | [Next ECS Update Container Timeout](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-timeout.md) |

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
aws ecs describe-services \

 --cluster <cluster> \

 --services <service> \

 --region <region> \

 --query "services[].taskDefinition"
```
```bash
aws ecs describe-task-definition \

 --task-definition <active-arn> \

 --query "taskDefinition.containerDefinitions[].[name,cpu,memory]"
```
```bash
aws ecs update-service --cluster <cluster> --service <service> --task-definition <original-task-definition-arn>
aws ecs deregister-task-definition --task-definition <chaos-task-definition-arn>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS update container resource limit registers a new revision of the target service's task definition with the container CPU \(`CPU_LIMIT`, in CPU units\) and memory \(`MEMORY_LIMIT`, in MB\) set to lower chaos values, updates the service to that revision for a configurable duration, then re-registers and restores the original revision. New tasks scheduled during the chaos window run with the tighter limits; the kernel and the ECS agent enforce them through cgroups \(and Fargate enforces them at the VM boundary\).

Use ECS update container resource limit to test how a workload behaves when its container resources shrink: whether the application throttles cleanly, whether OOM kills happen at predictable thresholds, and whether autoscaling, retries, and alerting respond correctly to a slow service.

Property

Value

**Fault ID**

`ecs-update-container-resource-limit`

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