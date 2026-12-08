---
title: "ecs-container-memory-hog"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-memory-hog.md
depth: 5
in_degree: 5
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **OOM kill behaviour:** When memory exceeds the container limit, does ECS OOM-kill the container cleanly, and does the service controller launch a replacement?
- **Cache eviction:** For caches that hold a large working set in memory, do they evict gracefully under pressure, or do they crash?
- **Memory leak detection:** Does monitoring detect rapidly rising memory usage within the alarm SLA?
- **GC pressure \(managed runtimes\):** Does the JVM/CLR/Go runtime stabilize, or does it enter a GC death spiral?
- **Recovery time:** When the stress ends, how quickly does memory return to baseline?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS service or cluster:** `CLUSTER_NAME` exists in `REGION` and uses the EC2 launch type. If `SERVICE_NAME` is set, the fault selects from that service's running tasks.
- **Container instances are SSM-managed:** Every EC2 container instance is registered with AWS Systems Manager.
- **ECS container metadata enabled:** Container metadata must be enabled so the fault can locate the target container on each host. Go to [Container metadata file](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/container-metadata.md) to enable it.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS container memory hog to an experiment in Chaos Studio.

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

Name of the target ECS service. When set, the fault selects `TASK_REPLICA_AFFECTED_PERC` of the service's running tasks.

`""`

`TASK_REPLICA_AFFECTED_PERC`

Percentage of running tasks to stress when `SERVICE_NAME` is set.

`100`

**Chaos**

`MEMORY_CONSUMPTION`

Amount of memory in MB to allocate per worker inside the container. Set to `0` and use `MEMORY_PERCENTAGE` for a percentage-based allocation.

`MEMORY_PERCENTAGE`

Percentage of the container's memory limit to allocate. Used only when `MEMORY_CONSUMPTION=0`.

`0`

`NUMBER_OF_WORKERS`

Number of worker threads that each allocate `MEMORY_CONSUMPTION` MB.

`1`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`INSTALL_DEPENDENCIES`

Install the stress tooling on each container instance if missing.

`true`

`DEFAULT_HEALTH_CHECK`

When `true`, the fault runs additional checks against ECS to verify task health.

`false`

`SEQUENCE`

Order in which multiple tasks are stressed: `parallel` issues the stress on all selected tasks at once; `serial` does so one at a time.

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

The fault resolves the running tasks for `SERVICE_NAME` \(or all tasks in `CLUSTER_NAME`\), picks `TASK_REPLICA_AFFECTED_PERC` of them, and dispatches a memory-allocation command via AWS Systems Manager Run Command to the EC2 host of each selected task. The command is scoped to the target container via ECS container metadata, holds the memory for `TOTAL_CHAOS_DURATION` seconds, and releases it at the end.
- The targeted containers' memory usage rises to \(`MEMORY_CONSUMPTION` × `NUMBER_OF_WORKERS`\) MB or to `MEMORY_PERCENTAGE` of the container limit.
- If the allocation exceeds the container's memory limit, ECS OOM-kills the container; the service controller launches a replacement.
- Application latency may rise; the memory-based autoscaling alarm may fire.
- Other containers on the same EC2 host may experience pressure depending on cgroup limits.
- CloudWatch metrics \(MemoryUtilization\) reflect the elevated usage.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Memory utilization:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ecs_memory_utilization` for the affected service.
- **Application latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert percentile latency SLOs.
- **OOM kills:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `aws ecs describe-tasks --query "tasks[].containers[].[exitCode,reason]"` and asserts on expected \(or unexpected\) OOM behaviour.
- **Autoscaling alarms:** Confirm memory-based scaling policy alarms fire when expected.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm memory pressure is applied:
1. Check memory utilization metrics. In the AWS console \(CloudWatch → ECS → ClusterName → ServiceName\), `MemoryUtilization` should rise sharply during the chaos window and fall after recovery.
2. Check for OOM kills.
Look for `OutOfMemoryError` in the reason field for containers that were OOM-killed.
3. Inspect SSM command status.
During the fault, you should see in-progress commands on the affected container instances.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod terminates the stress process on each host. Memory returns to baseline.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command.
- **Manual recovery:** If the fault exits before cleanup runs, stop the stress process by sending an SSM command to kill the relevant process on the affected hosts.
- **Workload recovery:** Tasks killed by OOM during the stress are rescheduled by the ECS service controller.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **EC2 launch type only:** The fault uses SSM Run Command against the underlying EC2 host. For Fargate use [ECS Fargate memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/fargate/ecs-fargate-memory-hog.md).
- **Container metadata must be enabled.**
- **SSM-managed hosts only.**
- **Linux-only.**
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS container memory hog fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ECS or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ecs:DescribeServices`, `ecs:DescribeTasks`, `ssm:SendCommand`, and `ssm:GetCommandInvocation`. When using `ASSUME_ROLE_ARN`, also confirm the source identity is trusted to assume the role. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

ECS container memory hog reports the container instance is not SSM-managed

The fault uses AWS Systems Manager Run Command on the underlying EC2 host. Confirm the SSM Agent is installed and running on the host, the host has an instance profile with `AmazonSSMManagedInstanceCore` \(or equivalent\), and the host appears in `aws ssm describe-instance-information`. After enabling SSM the instance may take a few minutes to register.

Memory utilization rises but containers are not OOM-killed

The most common causes are: `MEMORY_CONSUMPTION` is below the container's memory limit; the host has swap configured and the workload swapped instead of OOM-killing; or the container limit is very high and you set `MEMORY_PERCENTAGE` too low. Raise `MEMORY_CONSUMPTION` \(or use `MEMORY_PERCENTAGE=90`\) and verify the container's memory limit in the task definition.

ECS container memory hog reports container metadata is missing

ECS container metadata must be enabled on the cluster for the fault to find the target container on the host. Set `ECS_ENABLE_CONTAINER_METADATA=true` in the ECS agent configuration on each container instance and restart the agent; existing tasks may need to be restarted to populate the metadata directory.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS container CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-cpu-hog.md): Stress CPU inside containers instead of memory.
- [ECS container IO stress](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-io-stress.md): Stress filesystem IO inside containers.
- [ECS Fargate memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/fargate/ecs-fargate-memory-hog.md): Memory stress for Fargate tasks \(different mechanism\).

| [Previous ECS Container IO Stress](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-io-stress.md) | [Next ECS Container Network Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-network-latency.md) |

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
    "ecs:ListContainerInstances",
    "ecs:DescribeContainerInstances"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "ssm:SendCommand",
    "ssm:CancelCommand",
    "ssm:GetCommandInvocation",
    "ssm:DescribeInstanceInformation",
    "ssm:CreateDocument",
    "ssm:DeleteDocument"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "ec2:DescribeInstances",
    "ec2messages:AcknowledgeMessage",
    "ec2messages:DeleteMessage",
    "ec2messages:FailMessage",
    "ec2messages:GetEndpoint",
    "ec2messages:GetMessages",
    "ec2messages:SendReply"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ecs list-tasks --cluster <cluster> --service-name <service> --desired-status STOPPED --region <region>
aws ecs describe-tasks --cluster <cluster> --tasks <arn> --region <region> \

 --query "tasks[].containers[].[name,exitCode,reason]"
```
```bash
aws ssm list-command-invocations --region <region> --details --filters "key=Status,value=InProgress"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS container memory hog allocates `MEMORY_CONSUMPTION` MB \(or `MEMORY_PERCENTAGE` percent of the container's memory limit\) using `NUMBER_OF_WORKERS` worker threads inside a percentage of running ECS tasks \(EC2 launch type\) for a configurable duration. The fault discovers the EC2 container instances hosting the target tasks and runs memory-stress commands inside the relevant containers via AWS Systems Manager Run Command on each host, scoped by ECS container metadata.

Use ECS container memory hog to test how an ECS workload behaves under sustained memory pressure that is contained to a subset of tasks: whether the container OOM-kills cleanly, whether application-level memory limits engage, whether replacement tasks recover quickly, and whether memory-based autoscaling responds correctly.

Property

Value

**Fault ID**

`ecs-container-memory-hog`

**Target**

Containers in ECS tasks on the EC2 launch type

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Amazon ECS on Fargate launch type and Windows container instances

**Reversible**

Yes. The fault removes its change on the instance when it ends.