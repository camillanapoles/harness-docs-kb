---
title: "ecs-container-volume-detach"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-volume-detach.md
depth: 5
in_degree: 4
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Stateful workload resilience:** When the data volume disappears, does the application fail fast with a clear error or hang waiting on IO?
- **Recovery after reattach:** When the volume returns, does the application reattach to the mount cleanly, or does it require a restart?
- **Replication failover:** For stateful services with replicas, does a healthy replica take over when its peer loses storage?
- **Storage monitoring:** Does CloudWatch \(or your monitoring\) detect the volume outage within the alarm SLA?
- **Backup readiness:** Is the runbook to restore from snapshot accurate and timed correctly when a volume becomes unreachable in production?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target ECS service:** `CLUSTER_NAME` exists in `REGION`. If `SERVICE_NAME` is set, the fault selects from that service's running tasks.
- **Tasks use an attachable volume:** The task definition mounts an EBS volume \(Fargate task volume support\) or the EC2 launch type uses an EBS-backed bind mount that can be detached at the EC2 level.

### PermissionsDirect link to heading(permissions)

The IAM principal the fault authenticates as needs the following AWS actions.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add ECS container volume detach to an experiment in Chaos Studio.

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

`REQUIRED_COMPATIBILITIES`

Comma-separated list of compatibilities \(`fargate`, `ec2`\) that a task must support to be considered.

`fargate,ec2`

`TASK_REPLICA_AFFECTED_PERC`

Percentage of qualifying tasks to detach volumes from.

`100`

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds. The volume stays detached for this period.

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

The fault resolves the running tasks for `SERVICE_NAME` filtered by `REQUIRED_COMPATIBILITIES`, picks `TASK_REPLICA_AFFECTED_PERC` of them, and calls `DetachVolume` on the EBS volume attached to each selected task. After `TOTAL_CHAOS_DURATION` seconds, the chaos pod calls `AttachVolume` to restore each volume to its original device.
- The target volumes transition from `in-use` to `detaching` to `available`.
- Reads and writes against the mount point inside the affected containers return IO errors.
- Stateful applications that depend on the volume \(databases, queues\) may exit, restart, or enter a degraded mode.
- ECS may attempt to restart the task if the application exits; without the volume, restarts may fail.
- CloudWatch EBS volume metrics show the detach.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Volume state:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `aws ec2 describe-volumes --volume-ids <id>` and asserts on `State`.
- **Application errors:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application-level IO error counters.
- **Task lifecycle:** Use a command probe that runs `aws ecs describe-tasks` and asserts on `lastStatus` and `desiredStatus`.
- **Replication health:** For replicated stateful workloads, use a Prometheus probe on replication-lag metrics.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the volume is detached and then reattached:
1. Inspect volume state.
During the fault `State` should be `available` \(detached\). After recovery it should be `in-use` again.
2. Inspect task state.
The task may be restarted; the resulting state depends on the application.
3. Check application logs. ECS task logs in CloudWatch should show IO errors during the chaos window and recovery messages after the volume returns.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls `AttachVolume` for every detached volume.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the reattach.
- **Manual recovery:** If the fault exits before reattach, run `aws ec2 attach-volume --volume-id <vol-id> --instance-id <i> --device <device>` with the values recorded in the chaos pod logs.
- **Workload recovery:** Depending on the application, you may need to remount the filesystem or restart the task.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Volume must be attachable:** Only EBS volumes that support detach/attach are affected; instance-store and ephemeral storage are not detached by the fault.
- **Multi-attach behaviour:** If the volume uses Multi-Attach, detaching from one instance leaves the volume available on the other; the fault still records the original attachment for reattach.
- **AZ constraints on reattach:** EBS volumes can only attach to instances in the same AZ; the fault preserves the original instance, so AZ constraints are honoured automatically.
- **Cross-region targeting:** A single experiment targets one region \(the value of `REGION`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ECS container volume detach fails with VolumeInUse or InvalidVolume.NotFound

`VolumeInUse` means another operation is in progress on the volume \(a snapshot, another detach, or an attachment change\). Wait a few seconds and retry. `InvalidVolume.NotFound` usually means the volume was deleted between discovery and the detach call; the most common cause is a parallel autoscaling or replacement event. Inspect `aws ec2 describe-volumes` and rerun.

Volume reattach fails after the chaos window

The most common causes are: the original instance was replaced during the chaos window \(autoscaling, manual termination\), so the device path is no longer valid; or another volume was attached to the same device path while the chaos volume was detached. Reattach the volume to the new instance manually with `aws ec2 attach-volume` to an unused device path.

Application does not see the volume after reattach

Even after reattach, the OS may not automatically remount the filesystem. SSH or SSM into the container instance and run `mount -a` \(Linux\) or restart the affected task so the mount is re-established. For stateful applications, follow the application's documented restart procedure to ensure clean recovery.

ECS container volume detach reports no candidate volumes were found

The most common causes are: `SERVICE_NAME` does not have tasks that match `REQUIRED_COMPATIBILITIES`; the task definition does not declare any EBS volume mounts; or the fault could not resolve the underlying volume ID from the task definition. Confirm with `aws ecs describe-tasks` and `aws ecs describe-task-definition` that the tasks expose an EBS volume.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EBS loss by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-id.md): Detach a specific EBS volume outside an ECS context.
- [EBS loss by tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-tag.md): Detach EBS volumes selected by tag.
- [ECS container IO stress](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-io-stress.md): Stress filesystem IO instead of detaching the volume.

| [Previous ECS Container Network Loss](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-container-network-loss.md) | [Next ECS Instance Stop](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ecs/ecs-instance-stop.md) |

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
    "ecs:DescribeTaskDefinition",
    "ecs:ListTasks",
    "ecs:RegisterTaskDefinition",
    "ecs:DeregisterTaskDefinition",
    "ecs:UpdateService"
   ],
   "Resource": "*"
  },
  {
   "Effect": "Allow",
   "Action": [
    "ec2:DescribeVolumes",
    "ec2:DescribeInstances",
    "ec2:AttachVolume",
    "ec2:DetachVolume"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ec2 describe-volumes \

 --region <region> \

 --volume-ids <vol-id> \

 --query "Volumes[].[VolumeId,State,Attachments[].Device]"
```
```bash
aws ecs describe-tasks --cluster <cluster> --tasks <arn> --region <region> \

 --query "tasks[].[lastStatus,desiredStatus]"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

ECS container volume detach detaches the data EBS volume attached to a percentage of running ECS tasks \(filtered by compatibility through `REQUIRED_COMPATIBILITIES`\) for a configurable duration, then reattaches the volume when the fault ends. While the volume is detached the application loses access to its mounted data; reads and writes against the detached path fail.

Use ECS container volume detach to test how a workload behaves when its mounted storage briefly disappears: whether the application surfaces a clear error, whether stateful services \(databases, queues\) recover cleanly when the volume returns, and whether your monitoring detects the storage outage quickly.

Property

Value

**Fault ID**

`ecs-container-volume-detach`

**Target**

EBS volumes attached to ECS tasks

**Failure type**

Storage

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Tasks without attached EBS volumes

**Reversible**

Yes. The fault reattaches each volume to its original device when it ends.