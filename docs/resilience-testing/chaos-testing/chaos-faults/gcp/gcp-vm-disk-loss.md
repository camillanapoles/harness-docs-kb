---
title: "gcp-vm-disk-loss"
path: /resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-disk-loss.md
depth: 4
in_degree: 3
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Storage loss handling:** When the data disk disappears, does the application surface a clean error or wedge on I/O?
- **Filesystem recovery:** Does the filesystem remount cleanly when the disk is reattached?
- **Stateful workload resilience:** Do databases \(Postgres, MySQL, Cassandra\) recover from a brief storage outage without data loss?
- **DR readiness:** Do snapshots and replicas catch up after the volume returns?
- **Monitoring fidelity:** Do alerts on `compute.googleapis.com/instance/disk/read_ops_count`, mount-point failures, and application errors fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target disks reachable:** Each entry in `DISK_VOLUME_NAMES` exists in the corresponding zone in `ZONES` and `GCP_PROJECT_ID`.
- **Disks are non-boot:** Boot disks are rejected. Verify with `gcloud compute disks describe <name> --zone=<zone> --format='value(users)'`.
- **GCP credentials available:** A service account key in a Harness file secret, or Workload Identity on GKE. Go to [GCP fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md) to set one up.
- **IAM permissions granted:** The service account includes the permissions listed below.

### PermissionsDirect link to heading(permissions)

The Google service account used by the chaos pod needs the following IAM permissions on the target project.

Granting `roles/compute.instanceAdmin.v1` is the simplest setup.

Go to [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) for the combined permissions that cover every GCP fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a service account key file secret in `GCP_AUTHENTICATION_SECRET` or with Workload Identity on GKE. Go to [GCP fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add GCP VM disk loss to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`GCP_PROJECT_ID`

ID of the GCP project that contains the disks.

`DISK_VOLUME_NAMES`

Comma-separated list of disk volume names to detach \(for example `data-1,logs-1`\).

`ZONES`

Comma-separated list of zones in the same order as `DISK_VOLUME_NAMES`.

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds. The disks stay detached for this period.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SEQUENCE`

Order in which multiple disks are detached: `parallel` or `serial`.

`parallel`

**Authentication**

`GCP_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the GCP service account JSON key. Not required when using Workload Identity.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault reads the current attachment for each disk in `DISK_VOLUME_NAMES` \(in the matching zone from `ZONES`\), calls `instances.detachDisk` to remove it from the attached VM, waits for `TOTAL_CHAOS_DURATION` seconds, then calls `instances.attachDisk` with the same device path to reattach it.
- Each affected VM's `/dev/disk/by-id/google-<device>` entry disappears for the duration.
- Filesystems mounted from the detached disk go into an I/O error state; processes accessing them block or return `EIO`.
- After the duration ends, the disks reattach with the same device name; depending on the workload, the filesystem may remount automatically or require manual `mount -a`.
- Cloud Monitoring metrics \(`disk/read_ops_count`, `disk/write_ops_count`\) drop to zero on the affected device for the duration.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Disk presence on the VM:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) that SSHs to the VM and runs `lsblk` / `mount | grep <device>`.
- **Application I/O errors:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application error counters \(Postgres `pg_stat_database_xact_rollback`, Cassandra disk-failure counters\).
- **Monitoring:** Use a Prometheus probe on `compute.googleapis.com/instance/disk/read_ops_count` to confirm I/O dropped during the chaos window.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect disk attachment state.
The `users` field should be empty during the chaos window and contain the VM URL afterwards.
2. Inspect the VM's block devices.
The detached device should not appear during the chaos window.
3. Inspect audit logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls `instances.attachDisk` to reattach every detached disk.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also reattaches the disks.
- **Manual recovery:** If a disk stayed detached, run `gcloud compute instances attach-disk <vm-name> --disk=<disk-name> --device-name=<device-name> --zone=<zone>` to reattach it \(device name is recorded in the chaos pod logs\).
- **Workload recovery:** Filesystems may need `mount -a` or an application restart depending on retry behavior.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Non-boot only:** Boot disks are not supported.
- **Same-project targeting:** A single experiment targets one `GCP_PROJECT_ID`.
- **Local SSDs unsupported:** Local SSDs cannot be detached and are rejected.
- **No mid-flight retarget:** Disk lists cannot be changed during the chaos window; abort and re-run to change them.
- **Filesystem remount is best-effort:** Whether the filesystem remounts automatically depends on the VM's fstab and the OS image; verify recovery in your workload's logs.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

GCP VM disk loss fails with disk is a boot disk

The fault rejects boot disks by design. Confirm `DISK_VOLUME_NAMES` contains only non-boot disks with `gcloud compute disks describe <disk-name> --zone=<zone> --format='value(users,boot)'`.

GCP VM disk loss fails with PermissionDenied

The service account used by the chaos pod is missing `compute.instances.attachDisk` or `compute.instances.detachDisk`. Grant `roles/compute.instanceAdmin.v1` on the target project. Go to [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) for the permissions each fault needs.

Disk reattached but filesystem did not remount

The filesystem may not auto-remount depending on `fstab` options. SSH into the VM and run `sudo mount -a` \(or remount the specific device explicitly\). For application-level recovery, restart the dependent service.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [GCP VM disk loss by label](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-disk-loss-by-label.md): Detach disks selected by label.
- [GCP VM instance stop](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-instance-stop.md): Stop the VM instead of detaching a disk.

| [Previous GCP SQL Instance Failover](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-sql-instance-failover.md) | [Next GCP VM Disk Loss by Label](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-disk-loss-by-label.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "permissions": [
  "compute.disks.get",
  "compute.disks.list",
  "compute.instances.get",
  "compute.instances.attachDisk",
  "compute.instances.detachDisk"
 ]
}
```
```bash
gcloud compute disks describe <disk-name> \

 --zone=<zone> \

 --format="value(users)"
```
```bash
gcloud compute ssh <vm-name> --zone=<zone> --command="lsblk"
```
```bash
gcloud logging read 'protoPayload.methodName=v1.compute.instances.detachDisk' --limit=10
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

GCP VM disk loss detaches one or more non-boot persistent disks listed in `DISK_VOLUME_NAMES` \(in `ZONES`, project `GCP_PROJECT_ID`\) from their attached VM instances for `TOTAL_CHAOS_DURATION` seconds, then reattaches them on the same device path. Boot disks are excluded by design.

Use GCP VM disk loss to test how a workload behaves when its storage disappears: whether the application surfaces `EIO`/IO errors cleanly, whether file systems remount correctly when the disk returns, whether backups and snapshot strategies cover sudden volume loss, and whether monitoring detects the volume loss within the alerting SLA.

Property

Value

**Fault ID**

`gcp-vm-disk-loss`

**Target**

Persistent disks attached to Compute Engine VMs

**Failure type**

Storage

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except boot disks and Local SSD

**Reversible**

Yes. The fault reattaches each disk to its original VM on the same device path when it ends.