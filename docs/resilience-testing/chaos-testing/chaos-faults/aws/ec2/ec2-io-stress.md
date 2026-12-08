---
title: "ec2-io-stress"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-io-stress.md
depth: 5
in_degree: 5
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Disk-bound latency:** When the filesystem is saturated, how much does p99 application latency rise?
- **Near-full disk handling:** When `FILESYSTEM_UTILIZATION_PERCENTAGE` pushes the disk past 90%, does the application detect it and fall back gracefully, or does it crash on the first failed write?
- **WAL flush stalls:** For a database, does the WAL writer keep up under disk pressure, or does transaction throughput collapse?
- **Log rotation failure:** Does the logger handle write failures without crashing the application?
- **Ephemeral-storage limits:** On EKS, does kubelet evict pods that exceed their `ephemeral-storage` limits?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target instance is reachable via SSM:** The instance has the SSM Agent running and an instance profile with `AmazonSSMManagedInstanceCore`.
- **Selector provided:** Either `EC2_INSTANCE_ID` or `EC2_INSTANCE_TAG` is set.
- **Volume mount path is writable:** `VOLUME_MOUNT_PATH` is a directory the stress workload can write to.

### PermissionsDirect link to heading(permissions)

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Required**

Tunable

Description

Default

`REGION`

AWS region that hosts the target instance.

`EC2_INSTANCE_ID` *or* `EC2_INSTANCE_TAG`

One of these must be set to select the target instance\(s\).

`""`

**Chaos**

`FILESYSTEM_UTILIZATION_BYTES`

Number of bytes to write to the filesystem. Mutually exclusive with `FILESYSTEM_UTILIZATION_PERCENTAGE`.

`0`

`FILESYSTEM_UTILIZATION_PERCENTAGE`

Percentage of the target filesystem to fill \(1-100\).

`10`

`VOLUME_MOUNT_PATH`

Path on the target instance where the stress workload writes.

`/tmp`

`NUMBER_OF_WORKERS`

Number of worker threads to use for IO stress.

`1`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

`INSTANCE_AFFECTED_PERC`

Percentage of matching instances to target \(only with `EC2_INSTANCE_TAG`\). `0` targets one instance.

`INSTALL_DEPENDENCIES`

Install the in-instance stress tool if missing. Set to `False` to skip.

`True`

`PROXY`

HTTP/HTTPS proxy used by the in-instance installer \(for example `https_proxy=http://proxy.server`\).

`""`

`SEQUENCE`

Order in which multiple instances are processed: `parallel` or `serial`.

`parallel`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

**Choose the right mount path**

The default `VOLUME_MOUNT_PATH=/tmp` may be on the root filesystem on small instances. Filling the root filesystem can prevent the application \(or kubelet\) from writing logs and recovering. Point `VOLUME_MOUNT_PATH` at a separate volume for production-like blast radius.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault sends an SSM Run Command to the selected instance\(s\) in `REGION` that runs `NUMBER_OF_WORKERS` filesystem-stress threads against `VOLUME_MOUNT_PATH`, writing `FILESYSTEM_UTILIZATION_BYTES` bytes \(or filling `FILESYSTEM_UTILIZATION_PERCENTAGE` of the filesystem\) for `TOTAL_CHAOS_DURATION` seconds.
- IO operations per second on the target filesystem climb to the saturation point of the underlying EBS volume.
- CloudWatch `VolumeReadOps` / `VolumeWriteOps` and `VolumeQueueLength` rise correspondingly.
- Application latency typically rises for any read or write path that touches the same volume.
- Free space on `VOLUME_MOUNT_PATH` decreases according to `FILESYSTEM_UTILIZATION_PERCENTAGE`; if it reaches 100%, further writes fail with `ENOSPC`.
- On EKS, pods writing to ephemeral storage may be evicted if they exceed their `ephemeral-storage` limit.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **EBS IO utilization:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ebs_volume_queue_length` to confirm saturation.
- **Free space:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `df -h <mount>` via SSM to track utilization.
- **Application write errors:** Use a Prometheus probe on application-specific write-error counters.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Check free space via SSM.
2. Check IO activity.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod terminates the stress workload and removes the temporary files it wrote.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio cancels the in-flight SSM command.
- **Manual cleanup of orphan files:** If the experiment exited unexpectedly, log into the instance via SSM Session Manager and remove temporary files under `VOLUME_MOUNT_PATH`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Linux-only payload:** The fault stresses Linux instances.
- **SSM Agent required:** Instances without the SSM Agent online cannot be targeted.
- **Filesystem may not recover free space immediately:** Some filesystems \(XFS, ext4\) hold deleted-but-still-open file handles. Free space may take a moment to reflect after cleanup.
- **EBS burst credits:** Sustained IO consumes EBS burst credits on gp2 / st1 / sc1 volumes. After the fault, IO performance may stay degraded until credits replenish.
- **Disk quotas:** If the target uses quotas, the stress workload may stop early when it hits the quota instead of reaching `FILESYSTEM_UTILIZATION_PERCENTAGE`.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EC2 IO stress fails with InvalidInstanceId

The SSM Agent is not online for the target instance. Confirm with `aws ssm describe-instance-information --filters "Key=InstanceIds,Values=<instance-id>"`. If missing, install the SSM Agent and attach an instance profile that includes `AmazonSSMManagedInstanceCore`.

EC2 IO stress runs but no IO activity is visible

The most common causes are: `VOLUME_MOUNT_PATH` does not exist on the target or is read-only; the in-instance stress tool failed to install \(set `INSTALL_DEPENDENCIES=True` and verify network egress, or use `PROXY`\); `FILESYSTEM_UTILIZATION_BYTES` is set to a tiny value; or you are watching CloudWatch metrics on the wrong volume. Run `iostat -x 1 5` via SSM during the fault to confirm activity locally.

EC2 IO stress filled the root filesystem and broke the instance

`VOLUME_MOUNT_PATH` was on the root filesystem, and the fault filled it to 100%. Connect via SSM Session Manager and free space by removing the temporary files under `VOLUME_MOUNT_PATH`. For future runs, point `VOLUME_MOUNT_PATH` at a dedicated data volume.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EC2 CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-cpu-hog.md): Stress CPU instead of disk.
- [EC2 memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-memory-hog.md): Stress memory instead of disk.
- [EBS loss by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-id.md): Detach a specific EBS volume entirely instead of stressing IO.

| [Previous EC2 HTTP Status Code](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-http-status-code.md) | [Next EC2 Memory Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-memory-hog.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
  {
   "Effect": "Allow",
   "Action": [
    "ec2:DescribeInstances",
    "ec2:DescribeInstanceStatus"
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
    "ssm:GetDocument",
    "ssm:DescribeDocument",
    "ssm:CreateDocument",
    "ssm:DeleteDocument"
   ],
   "Resource": "*"
  }
 ]
}
```
```bash
aws ssm send-command \

 --region <region> \

 --instance-ids <id> \

 --document-name AWS-RunShellScript \

 --parameters 'commands=["df -h <VOLUME_MOUNT_PATH>"]'
```
--parameters 'commands=["iostat -x 1 5"]'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EC2 IO stress generates sustained filesystem read and write load on a target EC2 instance for a configurable duration. The fault writes a configurable number of bytes \(or fills a configurable percentage of the filesystem\) at `VOLUME_MOUNT_PATH` and runs `NUMBER_OF_WORKERS` worker threads. The workload is dispatched via AWS Systems Manager Run Command.

Use EC2 IO stress to test how a workload reacts when its disk is saturated: do writes block, does the database fall behind on WAL flushes, does an ephemeral-storage limit kick in, does log rotation fail?

Property

Value

**Fault ID**

`ec2-io-stress`

**Target**

EC2 instances

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except Windows instances

**Reversible**

Yes. The fault stops the stress workers and deletes their files when it ends.