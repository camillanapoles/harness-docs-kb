---
title: "gcp-vm-disk-loss-by-label"
path: /resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-disk-loss-by-label.md
depth: 4
in_degree: 3
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Tagged subset disk loss:** When `DISK_AFFECTED_PERCENTAGE` of disks labeled `DISK_VOLUME_LABEL` disappear, do dependents handle the failure cleanly?
- **Stateful workload resilience:** Do replicated stateful workloads \(Cassandra, Postgres replicas\) survive losing a labeled subset of storage?
- **DR rehearsal:** Validate the recovery procedure for losing a tagged subset of disks across zones.
- **Monitoring fidelity:** Do alerts on disk I/O and application errors fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Label exists on at least one disk:** `DISK_VOLUME_LABEL` \(formatted `key:value`\) matches at least one non-boot disk in `ZONES`/`GCP_PROJECT_ID`.
- **Disks are non-boot:** Boot disks are rejected by design.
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

Configure the following tunables when you add GCP VM disk loss by label to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`GCP_PROJECT_ID`

ID of the GCP project that contains the disks.

`ZONES`

Comma-separated list of zones to scan for the label.

`DISK_VOLUME_LABEL`

Label that selects the target disks \(format `key:value`, for example `tier:data`\).

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds. The disks stay detached for this period.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`DISK_AFFECTED_PERCENTAGE`

Percentage of label-matching disks to detach \(0-100\). Empty defaults to all matches.

`""`

`SEQUENCE`

Order in which selected disks are detached: `parallel` or `serial`.

`parallel`

**Authentication**

`GCP_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the GCP service account JSON key. Not required when using Workload Identity.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault lists non-boot Compute Engine disks across `ZONES` \(in `GCP_PROJECT_ID`\) that match `DISK_VOLUME_LABEL`, picks `DISK_AFFECTED_PERCENTAGE` of them, calls `instances.detachDisk` for each on its attached VM, waits for `TOTAL_CHAOS_DURATION`, then calls `instances.attachDisk` to reattach with the same device path.
- Each affected VM loses the matching disk for the duration; the device entry disappears under `/dev/disk/by-id/`.
- Filesystems mounted from the detached disk go into an I/O error state; processes accessing them block or return `EIO`.
- After the duration ends, the disks reattach with the same device name.
- Cloud Monitoring metrics \(`disk/read_ops_count`, `disk/write_ops_count`\) drop to zero on the affected devices for the duration.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Disk count by label:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `gcloud compute disks list --filter='labels.<key>=<value>' --format='value(users)'` and assert some had an empty `users` field during the chaos window.
- **Application I/O errors:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application error counters.
- **End-to-end availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint that exercises a write path.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. List affected disks.
You should see empty `users` rows during the chaos window and populated `users` rows afterwards.
2. Inspect Cloud Monitoring. Use the Cloud Console to confirm `disk/read_ops_count` dropped on the affected devices.
3. Inspect audit logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls `instances.attachDisk` to reattach every detached disk.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also reattaches the disks.
- **Manual recovery:** Run `gcloud compute instances attach-disk <vm-name> --disk=<disk-name> --device-name=<device-name> --zone=<zone>` for any disk that stayed detached.
- **Workload recovery:** Filesystems may need `mount -a` or an application restart depending on retry behavior.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Non-boot only:** Boot disks are not supported.
- **Same-project targeting:** A single experiment targets one `GCP_PROJECT_ID`.
- **Label scoped to listed zones:** Disks in zones not listed in `ZONES` are not considered.
- **Percentage rounding:** `DISK_AFFECTED_PERCENTAGE` rounds down; empty selects all matches.
- **No mid-flight retarget:** Label or percentage cannot be changed during the chaos window.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

GCP VM disk loss by label fails with no matching disks

Confirm `DISK_VOLUME_LABEL` is formatted `key:value` and the zones in `ZONES` contain non-boot disks with that label. List them with `gcloud compute disks list --filter='labels.<key>=<value>' --format='table(name,zone,users)'`.

GCP VM disk loss by label fails with PermissionDenied

The service account used by the chaos pod is missing `compute.disks.list`, `compute.instances.attachDisk`, or `compute.instances.detachDisk`. Grant `roles/compute.instanceAdmin.v1` on the target project. Go to [GCP fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/permissions.md) for the permissions each fault needs.

Disks reattached but filesystems did not remount

The filesystem may not auto-remount depending on `fstab` options. SSH into each affected VM and run `sudo mount -a` \(or remount the specific device\). For application-level recovery, restart the dependent service.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [GCP VM disk loss](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-disk-loss.md): Detach named disks instead of label-selected ones.
- [GCP VM instance stop by label](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-instance-stop-by-label.md): Stop the VMs instead of detaching disks.

| [Previous GCP VM Disk Loss](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-disk-loss.md) | [Next GCP VM Instance Stop](../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-instance-stop.md) |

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
gcloud compute disks list \

 --filter="labels.<key>=<value>" \

 --format="table(name,zone,users)"
```
```bash
gcloud logging read 'protoPayload.methodName=v1.compute.instances.detachDisk' --limit=20
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

GCP VM disk loss by label resolves the set of non-boot persistent disks matching `DISK_VOLUME_LABEL` in the zones listed in `ZONES` \(project `GCP_PROJECT_ID`\), selects `DISK_AFFECTED_PERCENTAGE` of them, detaches them from their attached VMs for `TOTAL_CHAOS_DURATION` seconds, then reattaches them.

Use GCP VM disk loss by label to test how a workload behaves when a labeled subset of storage volumes disappears: whether the application surfaces clean `EIO` errors, whether stateful workloads recover, whether DR procedures kick in, and whether monitoring detects the volume loss within the alerting SLA.

Property

Value

**Fault ID**

`gcp-vm-disk-loss-by-label`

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