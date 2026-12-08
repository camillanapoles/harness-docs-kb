---
title: "ecs-task-scale"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-scale.md
depth: 5
in_degree: 3
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Scale-down impact:** When the service is scaled below its normal desired count, do remaining tasks absorb the traffic and stay within latency SLOs?
- **Scale-up cold start:** When the service suddenly doubles in size, do new tasks start, register with the load balancer, and warm up within the deployment health check window?
- **Downstream connection pools:** Does a scale-up cause connection-pool exhaustion in a downstream database or cache, and does the system shed load gracefully?
- **Autoscaling alarms:** Do CloudWatch alarms \(CPU, memory, request count\) fire and unmuted within the expected SLA when the service deliberately undersize?
- **Capacity provider behaviour:** For ASG-backed capacity providers, does the cluster scale out to meet the new desired count, and is the time to ready reasonable?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS services:** Every service named in `SERVICE_NAMES` exists in `CLUSTER_NAME` within `REGION` and has a non-zero desired count at the start of the experiment.
- **Capacity to scale up \(when**`REPLICAS`**is larger than current\):** The cluster has free CPU and memory to host the additional tasks, or the capacity provider is allowed to scale.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.
- `ecs:DescribeServices` is used to read the current desired count before the fault.
- `ecs:UpdateService` drives the fault.
- `ecs:ListTasks` and `ecs:DescribeTasks` are used by the verification step to confirm the new desired count is reached.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS task scale to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`CLUSTER_NAME`

Name of the target ECS cluster.

`SERVICE_NAMES`

Comma-separated list of ECS service names to scale. Every named service is set to `REPLICAS`.

`REGION`

AWS region that hosts the ECS cluster \(for example `us-east-1`\).

`REPLICAS`

Desired count to set for each target service during the fault.

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The service is held at `REPLICAS` for this period, then restored to its original count.

`60`

`SEQUENCE`

Order in which multiple services are scaled: `parallel` issues all `UpdateService` calls at once; `serial` issues them one at a time.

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

The fault reads the current desired count of every service in `SERVICE_NAMES`, calls `UpdateService` to set the desired count to `REPLICAS`, waits for `TOTAL_CHAOS_DURATION` seconds, then calls `UpdateService` again to restore each service's original desired count.
- When `REPLICAS` is lower than the current desired count, the ECS service controller stops `current - REPLICAS` tasks \(oldest first by default\).
- When `REPLICAS` is higher than the current desired count, the controller calls `RunTask` to launch `REPLICAS - current` additional tasks; if there is insufficient capacity, the deployment stalls until capacity becomes available or the deployment circuit breaker fires.
- The load balancer target group is updated as tasks register and deregister.
- CloudWatch metrics such as `RunningTaskCount` and \(for ALB-backed services\) `HealthyHostCount` reflect the new size.
- Autoscaling alarms \(if configured\) may trigger; the fault overrides the autoscaling controller only for the duration of the experiment.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application availability:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) to detect downtime when scaling down, and to measure cold-start latency when scaling up.
- **Running task count:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ecs_running_task_count` to confirm the target count is reached.
- **Latency:** Use a Prometheus probe on a percentile latency metric \(for example `aws_applicationelb_target_response_time`\) to detect SLO breaches during scale changes.
- **Downstream dependencies:** Use a Prometheus probe on database connection counts or queue depths to detect scale-induced fan-out problems.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the service is at the chaos size and then restored:
1. Inspect service desired vs running count.
During the fault `desiredCount` should equal `REPLICAS`. After recovery it should return to the pre-fault value.
2. List running tasks.
The number of returned ARNs should match the current desired count once the deployment stabilizes.
3. Watch the service event stream.
Look for "service ... has started ... tasks" and "service ... has stopped ... tasks" events confirming the scale change.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls `UpdateService` with the original desired count. The ECS service controller restores the count on its own schedule.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the restore call.
- **Manual recovery:** If the fault exits before the restore call \(for example because of an IAM failure on the restore\), set the desired count manually with `aws ecs update-service --desired-count <original>`.
- **Autoscaling reconciliation:** Application Auto Scaling may take a few minutes to converge on the steady-state target after the fault ends; this is normal.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Single chaos size per experiment:** The fault sets every service in `SERVICE_NAMES` to the same `REPLICAS` value. Use multiple experiments if different services need different chaos sizes.
- **Autoscaling override window:** While the fault is active, the desired count is held; autoscaling alarms may fire but cannot scale the service until the fault ends.
- **Deployment circuit breaker can roll back:** If the new desired count cannot be reached because of capacity or task-start failures, the deployment circuit breaker rolls the service back, which the fault treats as a failure.
- **No per-task targeting:** The fault changes service capacity, not individual task identity. Use [ECS task stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-stop.md) when you need to kill specific replicas.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS task scale fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ECS permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ecs:DescribeServices` and `ecs:UpdateService` for the target cluster. When using `ASSUME_ROLE_ARN`, also confirm the source identity is trusted to assume the role. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

ECS task scale leaves runningCount below REPLICAS at the end of the chaos window

The service could not reach the target desired count within the chaos window. The most common causes are: insufficient cluster capacity \(CPU or memory\) to schedule more tasks; the capacity provider could not scale the ASG fast enough; task placement constraints \(`distinctInstance`, `attribute`, `instanceType`\) cannot be satisfied; or container start failures are tripping the deployment circuit breaker. Inspect `aws ecs describe-services` events and check the ASG scaling activity.

Autoscaling fights with ECS task scale

Application Auto Scaling continues to compute target capacity based on alarms while the fault is active. The fault holds the desired count via `UpdateService`, which overrides autoscaling for that window; autoscaling resumes when the fault ends. If you need to suppress autoscaling during the experiment, suspend the scalable target before the fault and resume after.

ECS task scale does not restore the original desired count

The fault stores the pre-fault desired count and calls `UpdateService` with that value at the end. If the restore fails \(for example because of an IAM permission failure on the restore call only\), the service is left at `REPLICAS`. Set the desired count manually with `aws ecs update-service` and check the chaos pod logs for the cause.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS task stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-stop.md): Stop specific tasks instead of changing service capacity.
- [ECS instance stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-instance-stop.md): Reduce capacity at the container-instance level.
- [ECS update container resource limit](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-update-container-resource-limit.md): Reduce CPU/memory limits to simulate resource starvation.

| [Previous ECS Network Restrict](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-network-restrict.md) | [Next ECS Task Stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-task-stop.md) |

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
    "ecs:UpdateService",
    "ecs:ListTasks",
    "ecs:DescribeTasks"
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

 --query "services[].[serviceName,desiredCount,runningCount,pendingCount]"
```
```bash
aws ecs list-tasks \

 --service-name <service> \

 --desired-status RUNNING \

 --region <region>
```
--query "services[].events[0:10]"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS task scale calls `UpdateService` on one or more ECS services to set their desired count to a chaos value \(`REPLICAS`\) for the duration of the fault, then restores the original desired count when the fault ends. The fault works with both EC2-backed and Fargate services and triggers normal ECS deployment behaviour \(tasks are added or stopped to match the new desired count\).

Use ECS task scale to test how a service behaves when it suddenly scales up \(cold-start storms, throttled downstream dependencies, license consumption\) or scales down \(request loss, latency spikes, downstream connection pool churn\), and to validate that autoscaling alarms and dashboards respond as expected.

Property

Value

**Fault ID**

`ecs-task-scale`

**Target**

ECS services

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault restores the original desired count when it ends.