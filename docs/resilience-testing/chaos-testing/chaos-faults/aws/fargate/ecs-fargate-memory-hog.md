---
title: "ecs-fargate-memory-hog"
path: /resilience-testing/chaos-testing/chaos-faults/aws/fargate/ecs-fargate-memory-hog.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **OOM behaviour:** When the sidecar consumes most of the task's memory budget, does the main container OOM-kill first, and does the task restart cleanly?
- **Autoscaling response:** Does the service's memory-based scaling policy fire and add capacity within the expected window?
- **Cache eviction:** For caches that hold a large working set in process memory, do they evict gracefully under pressure, or do they crash?
- **Memory-safe languages vs unsafe:** Does the application's GC behaviour stabilize, or does it enter a death spiral?
- **Recovery time:** When the chaos sidecar is removed, how quickly does the workload return to baseline memory utilization?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS Fargate service:** `SERVICE_NAME` exists in `CLUSTER_NAME` within `REGION` and runs on the Fargate launch type with at least one running task.
- **Sufficient task memory budget:** The task definition has enough memory allocated that adding the sidecar's reservation is meaningful but does not violate Fargate's valid CPU/memory combinations.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS Fargate memory hog to an experiment in Chaos Studio.

**Required**

Tunable

Description

`CLUSTER_NAME`

Name of the target ECS cluster.

`SERVICE_NAME`

Name of the target ECS service.

`REGION`

AWS region that hosts the ECS cluster \(for example `us-east-1`\).

**Chaos**

`MEMORY_IN_MEGABYTE`

Amount of memory \(in MB\) the chaos sidecar allocates inside the task.

`500`

`SIDECAR_CONTAINER`

Name to use for the chaos sidecar container in the task definition. Must not clash with any existing container name in the task.

`default`

`TASK_REPLICA_AFFECTED_PERC`

Percentage of task replicas to affect through the deployment.

`100`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The service runs on the chaos revision \(with the stress sidecar\) for this period.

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

The fault reads the current task definition for `SERVICE_NAME`, registers a new revision with an additional chaos sidecar \(`SIDECAR_CONTAINER`\) configured to allocate `MEMORY_IN_MEGABYTE` MB, updates the service to that revision, waits for `TOTAL_CHAOS_DURATION` seconds, then restores the original revision and deregisters the chaos revision.
- A new task definition revision is registered with the chaos sidecar added.
- The service deploys new tasks on the chaos revision; old tasks drain.
- Inside the new tasks, the sidecar allocates and holds the requested memory. Because Fargate enforces task-level memory, the main container's available memory is reduced.
- If the combined working set exceeds the task's memory limit, ECS OOM-kills the container that exceeded its limit \(usually whichever container hit its container-level limit first\). Frequently, this is the chaos sidecar itself.
- Application latency may rise; the memory-based autoscaling alarm may fire.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Memory utilization:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ecs_memory_utilization` for the service to confirm utilization rises.
- **Task OOM count:** Use a Prometheus probe on a counter incremented when ECS reports OOM-killed containers \(visible via `aws ecs describe-tasks --query "tasks[].containers[].exitCode"`\).
- **Application latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert percentile latency stays within SLO.
- **Autoscaling alarm:** Confirm the memory-based scaling policy alarm fires when expected.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the chaos revision is active and memory utilization rose:
1. Inspect the active task definition.
During the fault the container list should include `SIDECAR_CONTAINER`; afterwards it should not.
2. Check memory utilization. In the AWS console \(or via CloudWatch Insights\), the service's `MemoryUtilization` should rise during the chaos window and fall after recovery.
3. Check for OOM kills.
Look for `OutOfMemoryError` in the reason field for containers that were OOM-killed.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod restores the original revision and deregisters the chaos revision.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore-and-deregister cleanup.
- **Manual recovery:** If the fault exits before cleanup, roll the service back manually with `aws ecs update-service --task-definition <original-arn>` and deregister the chaos revision.
- **Workload recovery:** Restarted tasks return to the original memory layout; in-memory state held by the OOM-killed processes is lost.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Fargate-only:** The fault is meaningful only on Fargate; for EC2 launch type, use [ECS container memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-memory-hog.md).
- **Valid CPU/memory pairings:** Adding the sidecar must not push the task definition outside Fargate's valid CPU/memory combinations; otherwise registration fails.
- **No in-place stress:** Existing tasks are not stressed; only new tasks on the chaos revision feel the load.
- **Sidecar name must be unique:** If a container named `SIDECAR_CONTAINER` already exists in the task, registration fails.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS Fargate memory hog fails with InvalidParameterException task cpu/memory invalid

Adding the chaos sidecar pushed the task definition outside Fargate's valid CPU/memory combinations. Either lower `MEMORY_IN_MEGABYTE`, increase the task-level memory allocation in the base task definition, or choose a different \(CPU, memory\) pairing that accommodates the sidecar. Valid combinations are documented in the AWS Fargate task definition guide.

Chaos sidecar is OOM-killed but main container is not

ECS OOM kills the container that first exceeds its container-level memory limit. If the sidecar has a smaller container-level memory limit than its allocation, it is killed first and the main container is not stressed. Either raise the sidecar's memory limit \(it is part of the chaos revision\) by increasing `MEMORY_IN_MEGABYTE` relative to the task budget, or choose a smaller task to make the effect visible.

Memory utilization does not rise during the chaos window

The most common causes are: the deployment never rolled over because `maximumPercent` prevents new tasks from starting; the sidecar started but exited immediately \(check the container's logs\); or the task-level memory allocation is so large that `MEMORY_IN_MEGABYTE` does not move the needle. Increase `MEMORY_IN_MEGABYTE`, set `maximumPercent` to `200`, or choose a smaller task.

Service is left on the chaos task definition after the experiment

If the experiment was stopped during cleanup, the service may still be on the chaos revision. Roll it back, then deregister the chaos revision:

The original task definition ARN is recorded in the chaos pod logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS Fargate CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/fargate/ecs-fargate-cpu-hog.md): Stress CPU inside Fargate tasks instead of memory.
- [ECS container memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-memory-hog.md): Stress memory inside containers on the EC2 launch type.
- [ECS update container resource limit](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-resource-limit.md): Reduce memory limits to simulate starvation instead of injection.

| [Previous ECS Fargate CPU Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/fargate/ecs-fargate-cpu-hog.md) | [Next Lambda](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/lambda.md) |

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
    "ecs:DescribeTasks",
    "ecs:ExecuteCommand"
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
aws ecs describe-task-definition \

 --task-definition <active-arn> \

 --query "taskDefinition.containerDefinitions[].name"
```
```bash
aws ecs list-tasks --cluster <cluster> --service-name <service> --desired-status STOPPED --region <region>
aws ecs describe-tasks --cluster <cluster> --tasks <arn> --region <region> \

 --query "tasks[].containers[].[name,exitCode,reason]"
```
```bash
aws ecs update-service --cluster <cluster> --service <service> --task-definition <original-task-definition-arn>
aws ecs deregister-task-definition --task-definition <chaos-task-definition-arn>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS Fargate memory hog consumes `MEMORY_IN_MEGABYTE` MB of memory inside a percentage of running ECS Fargate tasks for a configurable duration. Because Fargate does not expose the underlying host, the fault adds a chaos sidecar container \(`SIDECAR_CONTAINER`\) to a new task definition revision and rolls the service onto that revision; the sidecar allocates and holds memory inside the same task boundary as the main container. When the fault ends, the original revision is restored and the sidecar is removed.

Use ECS Fargate memory hog to test how a Fargate service behaves under sustained memory pressure inside the same task as the workload: whether the main container is OOM-killed first, whether the application detects low-memory conditions and sheds load, and whether memory-based autoscaling reacts correctly.

Property

Value

**Fault ID**

`ecs-fargate-memory-hog`

**Target**

ECS tasks on Fargate

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Amazon ECS on EC2 launch type and Tasks that already contain a container named `SIDECAR_CONTAINER`

**Reversible**

Yes. The fault restores the original task definition revision when it ends.