---
title: "vmware-io-stress"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-io-stress.md
depth: 5
in_degree: 4
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **IO pressure on a vSphere VM:** When disk throughput saturates, does application latency stay inside the SLA?
- **Database resilience:** Does the database queue writes correctly when fsync latency spikes?
- **Datastore impact:** Do co-tenant VMs on the same datastore degrade?
- **Monitoring fidelity:** Do vCenter datastore counters fire alerts inside the SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **vCenter reachable:** The chaos infrastructure can reach `GOVC_URL` over port 443.
- **VMware Tools running on the guest:** Verify with `vmware-toolbox-cmd -v` inside the VM.
- **Stress binary installed inside the guest:** Go to to install `stress-ng`.
- **Free space in the target filesystem:** The guest filesystem has enough free space to absorb `FILESYSTEM_UTILIZATION_BYTES` or `FILESYSTEM_UTILIZATION_PERCENTAGE` worth of writes.
- **vCenter chaos role:** `GOVC_USERNAME` is mapped to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md).

### PermissionsDirect link to heading(permissions)

**On vCenter.** Map `GOVC_USERNAME` to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md). The role needs:
- Virtual machine → Guest operations → Program execution, Modifications, Queries.

**On the guest OS.** `VM_USER_NAME` must be able to execute the IO stress binary and write into the working directory.

Go to [VMware fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) for the combined permissions that cover every VMware fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to vCenter with `GOVC_USERNAME` and `GOVC_PASSWORD`, and to the guest with `VM_USER_NAME` and `VM_PASSWORD`. Go to [VMware fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store them.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add VMware IO stress to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`VM_NAME`

Name of the target VM as it appears in vCenter.

`VM_USER_NAME`

OS user account on the target VM.

`VM_PASSWORD`

Password for `VM_USER_NAME`.

**Stress parameters**

`FILESYSTEM_UTILIZATION_PERCENTAGE`

Percentage of available filesystem to write to. Ignored when `FILESYSTEM_UTILIZATION_BYTES` is set.

`10`

`FILESYSTEM_UTILIZATION_BYTES`

Amount of data to write in GB. Takes precedence over `FILESYSTEM_UTILIZATION_PERCENTAGE` when set.

`""`

`NUMBER_OF_WORKERS`

Number of IO worker processes.

`4`

`VOLUME_MOUNT_PATH`

Filesystem path on the guest where the workers write.

`""` \(defaults to the working dir of the stress process\)

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds.

`30`

`CHAOS_INTERVAL`

Delay in seconds between iterations.

`SEQUENCE`

Order in which multiple targets are stressed: `parallel` or `serial`.

`parallel`

**Authentication**

`GOVC_URL`

vCenter server URL.

`""`

`GOVC_USERNAME`

vCenter user mapped to the chaos role.

`""`

`GOVC_PASSWORD`

Password for `GOVC_USERNAME`.

`""`

`GOVC_INSECURE`

Skip SSL certificate verification when set to `true`.

`true`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to vCenter, opens a Guest Operations session on `VM_NAME` as `VM_USER_NAME`, launches `NUMBER_OF_WORKERS` IO workers that write `FILESYSTEM_UTILIZATION_PERCENTAGE` percent of the filesystem \(or `FILESYSTEM_UTILIZATION_BYTES` GB\) under `VOLUME_MOUNT_PATH` for `TOTAL_CHAOS_DURATION` seconds, then stops the workers and removes the scratch files.
- Disk read/write throughput on `VM_NAME` saturates the underlying datastore.
- Application IO latency may rise.
- vCenter datastore counters \(`datastore.totalWriteLatency.average`, `datastore.numberWriteAveraged.average`\) reflect the activity.
- After the duration ends, the workers exit and IO returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Disk IO:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_disk_io_time_seconds_total` from a node exporter inside the VM.
- **Application:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert latency stays inside the SLA.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect vCenter datastore performance. In vCenter UI, open Datastore → Monitor → Performance for the datastore backing the VM.
2. SSH and run `iostat -x 1`. Throughput on the target disk should spike during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops the workers and removes scratch files via Guest Operations.
- **Abort the experiment early:** Stopping the experiment also stops the workers.
- **Manual recovery:** SSH and `sudo pkill -f stress-ng`, then `rm -rf` any leftover scratch files under `VOLUME_MOUNT_PATH`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Disk full risk:** Setting `FILESYSTEM_UTILIZATION_PERCENTAGE` close to 100 can fill the filesystem before the fault ends.
- **VMware Tools required:** Without VMware Tools, the fault cannot run.
- **Datastore contention:** Stressing IO can affect co-tenant VMs on the same datastore.
- **Single VM per run:** Each fault run targets one `VM_NAME`.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VMware IO stress fails with no space left on device

The chosen `VOLUME_MOUNT_PATH` does not have enough free space for `FILESYSTEM_UTILIZATION_BYTES` or `FILESYSTEM_UTILIZATION_PERCENTAGE`. Run `df -h` inside the guest to check free space, then either point `VOLUME_MOUNT_PATH` at a roomier filesystem or reduce the request.

VMware IO stress fails with VMware Tools not running

The Guest Operations API requires VMware Tools to be installed and running on the target VM. Install or restart `open-vm-tools` or VMware Tools on the guest and retry.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [VMware CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-cpu-hog.md): Stress CPU instead of disk IO.
- [VMware memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-memory-hog.md): Stress memory instead of disk IO.

| [Previous VMware HTTP Response Modify](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-http-response-modify.md) | [Next VMware Memory Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-memory-hog.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware IO stress drives disk IO on the Linux VM `VM_NAME` by running `NUMBER_OF_WORKERS` IO worker processes that each consume `FILESYSTEM_UTILIZATION_PERCENTAGE` percent of available filesystem \(or `FILESYSTEM_UTILIZATION_BYTES` GB when set\) for `TOTAL_CHAOS_DURATION` seconds, then stops the workers. The fault uses VMware Tools \(Guest Operations API\) to run the stress workload inside the guest as `VM_USER_NAME`.

Use VMware IO stress to test how a workload on a VMware-hosted VM behaves when storage throughput is saturated: whether IO latency stays inside the SLA, whether databases queue writes correctly, whether vSphere DRS reacts to datastore latency, and whether monitoring detects the saturation within the alerting SLA.

Property

Value

**Fault ID**

`vmware-io-stress`

**Target**

Linux VMs on vCenter

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

Linux VMs with VMware Tools in all

**Reversible**

Yes. The fault stops the IO workers and deletes their files when it ends.