---
title: "ebs-loss-by-id"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-id.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **IO error handling:** When the data volume disappears, does the application surface a clean error or hang?
- **Database failover:** Does a stateful workload \(database, message broker\) fail over to a replica, and how long until the replica is fully promoted?
- **Recovery after reattach:** When the volume comes back, does the application reconnect cleanly, or does it require manual intervention \(remount, restart\)?
- **Detached-volume detection:** Does monitoring fire the right alert at the right time, and does the runbook actually point at the cause?
- **Disaster-recovery rehearsal:** Validate that the recovery procedure for a missing volume works end to end.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target volume identified:** `EBS_VOLUME_ID` is the ID of an existing EBS volume in `REGION` that is in `in-use` state.
- **Volume is detachable:** The volume is not the root volume of a running instance, or `force=true` is acceptable \(root volumes can be detached but require the instance to be stopped first\).

### PermissionsDirect link to heading(permissions)
- `ec2:DescribeVolumes` resolves `EBS_VOLUME_ID` and captures the current attachment \(instance ID \+ device name\) so the volume can be reattached after the fault.
- `ec2:DetachVolume` drives the fault.
- `ec2:AttachVolume` restores the attachment at the end of the fault.
- `ec2:DescribeInstances` confirms the instance the volume reattaches to is still running.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Required**

Tunable

Description

Default

`EBS_VOLUME_ID`

ID of the target EBS volume \(for example `vol-0a1b2c3d4e5f67890`\).

`REGION`

AWS region that hosts the target volume.

**Chaos**

`TOTAL_CHAOS_DURATION`

Duration of the detached state in seconds.

`30`

`CHAOS_INTERVAL`

Time interval between successive iterations of the detach-attach cycle \(in seconds\).

`DEFAULT_HEALTH_CHECK`

When `true`, the fault performs default health checks against the volume's attachment state.

`false`

`SEQUENCE`

Reserved for parity with other faults; the fault targets one volume.

`parallel`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

**Detach is disruptive**

A detach call interrupts in-flight IO on the volume. Plan around the workload's tolerance for sudden IO loss, and ensure backups exist before targeting a production volume.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault looks up `EBS_VOLUME_ID` in `REGION`, captures its current attachment \(instance ID and device name\), calls `DetachVolume`, waits `TOTAL_CHAOS_DURATION` seconds, then calls `AttachVolume` to restore the original attachment.
- The volume transitions from `in-use` to `detaching` to `available` within seconds.
- The instance that owned the volume sees an IO error on the device once in-flight IO completes or fails.
- Filesystems mounted from the volume become inaccessible; reads and writes return EIO.
- Applications either log the IO failure cleanly or hang waiting for it, depending on how they handle disk errors.
- At the end of the fault, the volume transitions back to `in-use` and the original instance may need to remount the filesystem \(the device file path returns but the kernel may have given up on the mountpoint\).

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Volume state:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `aws ec2 describe-volumes --volume-ids <id>` and asserts on `State`.
- **CloudWatch volume metrics:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ebs_volume_queue_length`; the metric goes to 0 while the volume is detached.
- **Application IO errors:** Use a Prometheus probe on the application's IO-error counter \(or any database-specific WAL-error metric\).
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Confirm the volume is detached.
The state should be `available` and `Attachments` empty.
2. After the fault ends, confirm the volume is attached again.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod reattaches the volume to the original instance and device.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio triggers the reattach call.
- **Manual recovery:** If the reattach call fails \(instance gone, device name conflict\), call `aws ec2 attach-volume --volume-id <id> --instance-id <id> --device <device>` manually.
- **Filesystem remount:** Even after a clean reattach, the kernel on the original instance may need a manual `mount` if the original mount was lost.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **No agent control on the instance:** The fault operates at the EBS API layer. The fault does not unmount the filesystem cleanly first, so the workload sees a hard IO failure rather than a graceful detach.
- **Reattach may fail:** If the original instance is stopped or terminated between detach and reattach, the reattach call fails. Recover manually.
- **Device name reuse:** The original device name \(for example `/dev/xvdf`\) must still be available on the original instance at reattach time. The fault does not free it for you.
- **Root volumes:** Cannot detach the root volume of a running instance. Stop the instance first.
- **Cross-AZ:** A volume cannot move between Availability Zones; the fault always reattaches to the same AZ.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EBS loss by ID fails with UnauthorizedOperation

The credentials supplied to the chaos pod do not have the required EC2 permissions in the target region. Confirm the IAM policy attached to the user, role, or IRSA service account includes `ec2:DetachVolume`, `ec2:AttachVolume`, `ec2:DescribeVolumes`, and `ec2:DescribeInstances`. When using `ASSUME_ROLE_ARN`, also confirm the trust policy allows the source identity. Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the actions each fault needs.

EBS loss by ID failed to reattach the volume

The most common causes are: the original instance was stopped or terminated between detach and reattach; the device name on the original instance is now occupied by another volume; or the volume is in a different AZ than the instance. Recover with `aws ec2 attach-volume --volume-id <volume-id> --instance-id <instance-id> --device <device>`; if that fails, attach to a different instance in the same AZ, mount, copy data off, and reattach to the intended instance manually.

EBS loss by ID detached but filesystem is read-only after reattach

The kernel marked the filesystem read-only after the hard detach. Connect to the instance via SSM Session Manager, unmount with `umount -lf <mount-point>` \(lazy \+ force\), run `fsck` if needed, then remount. For production-critical volumes, snapshot the volume before chaos and consider running `fsck` during a maintenance window after the experiment.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EBS loss by tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-tag.md): Detach EBS volumes selected by tag instead of by ID.
- [EC2 IO stress](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-io-stress.md): Saturate filesystem IO instead of detaching the volume.
- [EC2 stop by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-id.md): Stop the whole host instead of detaching one volume.

| [Previous EBS](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs.md) | [Next EBS Loss by Tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-tag.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Version": "2012-10-17",
 "Statement": [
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

 --volume-ids <volume-id> \

 --query "Volumes[0].[State,Attachments]"
```
--query "Volumes[0].[State,Attachments[0].InstanceId,Attachments[0].Device]"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EBS loss by ID detaches an EBS volume by its volume ID for a configurable duration and reattaches it at the end of the fault. The fault calls AWS EC2 APIs directly; no agent on the host instance is required.

Use EBS loss by ID to test how a workload behaves when its storage disappears: does the application surface a clean IO error, does the database fail over to a replica, does the application crash, does monitoring fire the right alert?

Property

Value

**Fault ID**

`ebs-loss-by-id`

**Target**

EBS volumes

**Failure type**

Storage

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault reattaches the volume to its original instance and device when it ends.