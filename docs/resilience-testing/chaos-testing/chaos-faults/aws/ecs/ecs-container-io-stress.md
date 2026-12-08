---
title: "ecs-container-io-stress"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-io-stress.md
depth: 5
in_degree: 5
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Disk saturation handling:** When the container's mounted volume is full, does the application surface a clear "disk full" error or silently corrupt data?
- **IO latency impact:** When IOPS are saturated, does request latency rise predictably, and does the application back off?
- **Log shipper resilience:** Do log shippers \(Fluent Bit, Vector\) buffer cleanly when the disk is busy, or do they drop logs?
- **Noisy-neighbour isolation:** Does IO pressure on one container affect sibling containers on the same EC2 host?
- **Recovery time:** When the stress ends, how quickly does free space and IOPS return to baseline?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS service or cluster:** `CLUSTER_NAME` exists in `REGION` and uses the EC2 launch type.
- **Container instances are SSM-managed:** Every EC2 container instance is registered with AWS Systems Manager.
- **ECS container metadata enabled.**
- **Writable mount path:** `VOLUME_MOUNT_PATH` exists inside the target container and is writable.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS container IO stress to an experiment in Chaos Studio.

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

`FILESYSTEM_UTILIZATION_BYTES`

Amount of data per worker to write \(in GB\). Set to `0` and use `FILESYSTEM_UTILIZATION_PERCENTAGE` for percentage-based stress.

`1`

`FILESYSTEM_UTILIZATION_PERCENTAGE`

Percentage of free space to write per worker. Used only when `FILESYSTEM_UTILIZATION_BYTES=0`.

`0`

`VOLUME_MOUNT_PATH`

Path inside the container at which to perform the writes. Must be writable.

`/tmp`

`NUMBER_OF_WORKERS`

Number of worker threads that each perform the writes in parallel.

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

The fault resolves the running tasks for `SERVICE_NAME` \(or all tasks in `CLUSTER_NAME`\), picks `TASK_REPLICA_AFFECTED_PERC` of them, and dispatches an IO-stress command via AWS Systems Manager Run Command to the EC2 host of each selected task. Each worker writes data to `VOLUME_MOUNT_PATH` inside the target container until `TOTAL_CHAOS_DURATION` elapses or the configured size is reached, then deletes the test files.
- The targeted containers' filesystem usage on `VOLUME_MOUNT_PATH` rises by \(`FILESYSTEM_UTILIZATION_BYTES` × `NUMBER_OF_WORKERS`\) GB, or by the equivalent percentage.
- Disk IOPS and throughput on the underlying volume rise; competing readers and writers experience higher latency.
- If the workload writes to the same path and that path fills up, the application may receive `ENOSPC` errors.
- CloudWatch IO metrics on the underlying EBS volume reflect the elevated activity.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Disk space:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `df` on the underlying host \(via SSM\) or inside the container and asserts free space stays above a threshold.
- **IO latency:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ebs_volume_read_latency` and `aws_ebs_volume_write_latency` to detect IO saturation.
- **Application errors:** Use a Prometheus probe on application-level error counters that include `ENOSPC` or "disk full" exceptions.
- **Log shipper backlog:** Use a Prometheus probe on the log shipper's buffer size.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm disk activity rose and recovered:
1. Check disk usage inside the container.
Usage on the relevant filesystem should rise during the chaos window and fall after recovery.
2. Check EBS IO metrics. In the AWS console \(CloudWatch → EBS → VolumeId\), `VolumeWriteBytes` and `VolumeWriteOps` should spike during the chaos window.
3. Inspect SSM command status.
During the fault, in-progress commands should appear on the affected container instances.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops the IO workers and deletes the test files. Free space and IO activity return to baseline.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the SSM command and cleans up the test files.
- **Manual recovery:** If the fault exits before cleanup, remove the test files inside `VOLUME_MOUNT_PATH` by sending an SSM `rm` command. The chaos pod logs include the exact file path pattern.
- **Workload recovery:** Tasks killed because of disk-full conditions are rescheduled by the ECS service controller.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **EC2 launch type only.**
- **Container metadata must be enabled.**
- **SSM-managed hosts only.**
- **Linux-only.**
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
- **Writes are to**`VOLUME_MOUNT_PATH`**:** Writes go where you point them; if that path is shared with the application's working set, you may cause it to spill or fail. Use a dedicated scratch path when possible.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS container IO stress fails with AccessDeniedException

The credentials supplied to the chaos pod do not have the required ECS or SSM permissions. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ecs:DescribeServices`, `ecs:DescribeTasks`, `ssm:SendCommand`, and `ssm:GetCommandInvocation`. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

ECS container IO stress reports VOLUME\_MOUNT\_PATH does not exist or is not writable

The fault writes test files inside the container at `VOLUME_MOUNT_PATH`. Confirm the path exists in the container image \(or is mounted by the task\), and that the user the container runs as has write permission. The default `/tmp` is writable in most images; non-default paths must be created explicitly in the Dockerfile.

Disk usage rises but the application does not surface any errors

The most common causes are: the application does not write to `VOLUME_MOUNT_PATH` and is unaffected; the filesystem has plenty of headroom and your `FILESYSTEM_UTILIZATION_BYTES` did not fill it; or the application is reading from a different volume. Choose `VOLUME_MOUNT_PATH` that overlaps the application's working set, and consider `FILESYSTEM_UTILIZATION_PERCENTAGE=90` to drive the volume close to full.

Test files remain on disk after the experiment

If the experiment was killed before cleanup, the test files may remain. Send an SSM command to the affected hosts to remove them using `AWS-RunShellScript` with an `rm -f` command targeting the iostress files under `/tmp`. The chaos pod logs include the exact filename pattern used.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [ECS container CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-cpu-hog.md): Stress CPU inside containers instead of disk.
- [ECS container memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-memory-hog.md): Stress memory inside containers.
- [ECS container volume detach](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-volume-detach.md): Detach a volume from a task instead of saturating it.

| [Previous ECS Container HTTP Status Code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-http-status-code.md) | [Next ECS Container Memory Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-memory-hog.md) |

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
aws ssm send-command \

 --region <region> \

 --document-name AWS-RunShellScript \

 --instance-ids <container-instance-id> \

 --parameters 'commands=["df -h"]'
```
```bash
aws ssm list-command-invocations --region <region> --details --filters "key=Status,value=InProgress"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS container IO stress runs `NUMBER_OF_WORKERS` IO-stress workers inside a percentage of running ECS tasks \(EC2 launch type\), writing `FILESYSTEM_UTILIZATION_BYTES` GB \(or `FILESYSTEM_UTILIZATION_PERCENTAGE` percent of free space\) to `VOLUME_MOUNT_PATH` for a configurable duration. The fault discovers the EC2 container instances hosting the target tasks and runs IO-stress commands inside the relevant containers via AWS Systems Manager Run Command on each host.

Use ECS container IO stress to test how an ECS workload behaves when filesystem IO is saturated: whether log shippers fall behind, whether applications that write checkpoints or queues stall, and whether the host's other tenants are affected. It is also useful to validate IO-based monitoring and alerting.

Property

Value

**Fault ID**

`ecs-container-io-stress`

**Target**

Containers in ECS tasks on the EC2 launch type

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Amazon ECS on Fargate launch type and Windows container instances

**Reversible**

Yes. The fault stops the stress workers and deletes their files when it ends.