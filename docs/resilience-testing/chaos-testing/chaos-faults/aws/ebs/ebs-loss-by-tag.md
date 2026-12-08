---
title: "ebs-loss-by-tag"
path: /resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-tag.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Replica absorption:** When a percentage of volumes tagged for a specific tier are detached, do remaining replicas serve the workload without dropping requests?
- **Stateful failover:** Does a database cluster fail over from primary to replica when the primary's data volume disappears?
- **Blast-radius validation:** Confirm that `VOLUME_AFFECTED_PERC` keeps the impact within the planned blast radius.
- **Observability:** Does the failure show up scoped to the tagged volumes rather than firing as a broad storage outage?
- **Disaster-recovery drills:** Rehearse the recovery procedure for losing a tagged subset of storage.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target volumes exist:** At least one volume in `REGION` carries the tag in `EBS_VOLUME_TAG` and is in `in-use` state.
- **Volumes are detachable:** Targets are not the root volumes of running instances.

### PermissionsDirect link to heading(permissions)
- `ec2:DescribeVolumes` resolves `EBS_VOLUME_TAG` to volume IDs and captures the current attachments so the volumes can be reattached after the fault.
- `ec2:DetachVolume` drives the fault.
- `ec2:AttachVolume` restores attachments at the end of the fault.
- `ec2:DescribeInstances` confirms the instances the volumes reattach to are still running.

Go to [AWS fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/permissions.md) for the combined permissions that cover every AWS fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a Harness file secret in `AWS_AUTHENTICATION_SECRET`, an IAM role for the chaos service account \(IRSA\), or a role in `ASSUME_ROLE_ARN`. Go to [AWS fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Required**

Tunable

Description

Default

`EBS_VOLUME_TAG`

Tag selector for target volumes \(for example `tier:cache`\).

`REGION`

AWS region that hosts the target volumes.

**Chaos**

`VOLUME_AFFECTED_PERC`

Percentage of matching volumes to detach. `0` targets one volume.

`0`

`TOTAL_CHAOS_DURATION`

Duration of the detached state in seconds.

`30`

`CHAOS_INTERVAL`

Time interval between successive detach-attach iterations \(in seconds\).

`DEFAULT_HEALTH_CHECK`

When `true`, the fault performs default health checks against the volumes' attachment states.

`false`

`SEQUENCE`

Order in which selected volumes are detached: `parallel` or `serial`.

`parallel`

**Authentication**

`ASSUME_ROLE_ARN`

ARN of an IAM role to assume on top of the base credentials.

`""`

`AWS_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the AWS credentials file. Not required when using IRSA.

`""`

**Detach is disruptive**

Each detach call interrupts in-flight IO on the volume. Plan blast radius with `VOLUME_AFFECTED_PERC` and ensure backups exist before targeting production volumes.

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault resolves the tag in `EBS_VOLUME_TAG` to a list of volume IDs in `REGION`, captures the current attachment of each \(instance ID \+ device name\), calls `DetachVolume` on the chosen percentage \(`VOLUME_AFFECTED_PERC`\), waits `TOTAL_CHAOS_DURATION` seconds, then calls `AttachVolume` to restore the original attachments.
- Each selected volume transitions from `in-use` to `detaching` to `available` within seconds.
- The instances that owned the volumes see IO errors on the affected devices once in-flight IO completes or fails.
- Filesystems mounted from the affected volumes become inaccessible; reads and writes return EIO.
- At the end of the fault, the volumes transition back to `in-use` on their original instances; the kernel may need a manual remount.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Volume state per ID:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `aws ec2 describe-volumes --filters "Name=tag:<key>,Values=<value>"` and asserts on `State`.
- **CloudWatch volume metrics:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `aws_ebs_volume_queue_length` for the affected volumes.
- **Application IO error rate:** Use a Prometheus probe on the application's IO-error or database-error counter.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running:
1. Confirm the tagged volumes are detached.
The expected fraction of volumes should report `available` during the fault and `in-use` after.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod reattaches each affected volume to its original instance and device.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio triggers the reattach calls for any volumes already detached.
- **Manual recovery:** For each volume the fault failed to reattach, call `aws ec2 attach-volume --volume-id <id> --instance-id <id> --device <device>` manually.
- **Filesystem remount:** Even after a clean reattach, the kernel on each original instance may need a manual `mount`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **No agent control on the instances:** The fault operates at the EBS API layer. Filesystems are not unmounted cleanly first, so workloads see hard IO failures.
- **Reattach may fail for a subset:** If any original instance is stopped or terminated between detach and reattach, that volume needs manual reattach.
- **Tag must resolve to at least one volume:** If `EBS_VOLUME_TAG` matches nothing in `REGION`, the fault fails fast with no impact.
- **Root volumes:** Cannot detach the root volume of a running instance. Stop the instance first.
- **Cross-AZ:** Volumes cannot move between AZs; the fault always reattaches in the same AZ.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

EBS loss by tag selects zero volumes

The most common causes are: `EBS_VOLUME_TAG` is misformatted \(correct form is `key:value`\); the tag key or value has a typo; the tag exists in a different region than `REGION`; or all matching volumes were in the `available` state \(already detached\) before the experiment started. Verify with `aws ec2 describe-volumes --filters "Name=tag:<key>,Values=<value>" --query "Volumes[].[VolumeId,State]"`.

EBS loss by tag detached the volumes but failed to reattach some of them

The most common causes are: an original instance was stopped or terminated between detach and reattach; the device name on the original instance is now occupied; or the volume is in a different AZ than the instance. For each affected volume run `aws ec2 describe-volumes --volume-ids <volume-id>` to see the current state, then call `aws ec2 attach-volume` manually with the captured instance ID and device name.

EBS loss by tag triggered a wider outage than expected

`VOLUME_AFFECTED_PERC` may have selected more volumes than intended, or the tag matched volumes outside the intended scope. List affected volumes with `aws ec2 describe-volumes --filters "Name=tag:<key>,Values=<value>" --query "Volumes[].VolumeId"` before re-running. Reduce `VOLUME_AFFECTED_PERC` and narrow the tag selector to constrain the blast radius.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [EBS loss by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-id.md): Detach a specific EBS volume by ID.
- [EC2 IO stress](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-io-stress.md): Saturate filesystem IO instead of detaching volumes.
- [EC2 stop by tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-tag.md): Stop tagged EC2 instances entirely.

| [Previous EBS Loss by ID](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ebs/ebs-loss-by-id.md) | [Next Load Balancers](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/load-balancers.md) |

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

 --filters "Name=tag:<key>,Values=<value>" \

 --query "Volumes[].[VolumeId,State,Attachments[0].InstanceId]"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

EBS loss by tag resolves EBS volumes by tag, detaches a configurable percentage of them for a configurable duration, and reattaches them afterwards. The fault calls AWS EC2 APIs directly; no agent on the host instances is required. Use the fault when you want to act on a logical group of volumes \(a tier, an environment, a service\) without pinning to specific volume IDs.

Use EBS loss by tag to test how workloads behave when a tagged subset of storage disappears: do replicas absorb the load, does a stateful workload fail over cleanly, does monitoring isolate the failure to the affected volumes?

Property

Value

**Fault ID**

`ebs-loss-by-tag`

**Target**

EBS volumes

**Failure type**

Storage

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault reattaches the volumes to their original instances and devices when it ends.