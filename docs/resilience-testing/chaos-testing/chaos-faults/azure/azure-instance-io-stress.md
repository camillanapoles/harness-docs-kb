---
title: "azure-instance-io-stress"
path: /resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-io-stress.md
depth: 4
in_degree: 3
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **IO pressure:** When the disk is saturated, does application latency stay inside the SLA?
- **Premium SSD bursting:** Does the disk burst credit cover the spike, or does throttling kick in?
- **Write-amplification:** Do logs, journals, or background writers degrade gracefully?
- **Monitoring fidelity:** Do alerts on `Disk Read Bytes` / `Disk Write Bytes` and disk queue depth fire inside the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target VMs reachable:** Each entry in `AZURE_INSTANCE_NAMES` exists in `RESOURCE_GROUP` and is in `running` state.
- **VM Agent and run-command enabled:** The Azure VM Agent must be running on the target VM.
- **Mount path exists:** `VOLUME_MOUNT_PATH` \(default `/tmp`\) must be a writable directory on the VM with enough free space for `FILESYSTEM_UTILIZATION_BYTES`.
- **Azure credentials available:** A service principal in a Harness file secret, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.

### PermissionsDirect link to heading(permissions)

The Azure principal used by the chaos pod needs the following role on the target resource group or subscription.

**Recommended built-in role:** `Virtual Machine Contributor`

**Custom role \(minimum actions\):** The same actions as Azure instance CPU hog apply. Go to to copy the custom role definition.

Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the combined permissions that cover every Azure fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a service principal file secret in `AZURE_AUTHENTICATION_SECRET`, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Azure instance IO stress to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`AZURE_INSTANCE_NAMES`

Comma-separated list of VM names.

`RESOURCE_GROUP`

Resource group that contains the VMs.

**Stress parameters**

`FILESYSTEM_UTILIZATION_BYTES`

Total bytes \(GB\) written by the stress workers. Ignored when `FILESYSTEM_UTILIZATION_PERCENTAGE > 0`.

`5`

`FILESYSTEM_UTILIZATION_PERCENTAGE`

Percentage of filesystem free space to use. Set to `0` to use `FILESYSTEM_UTILIZATION_BYTES`.

`0`

`NUMBER_OF_WORKERS`

Number of parallel IO stress workers.

`1`

`VOLUME_MOUNT_PATH`

Filesystem path used as the stress target.

`/tmp`

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SCALE_SET`

Set to `enable` when the VMs belong to a Virtual Machine Scale Set.

`""`

`SEQUENCE`

Order in which multiple instances are stressed: `parallel` or `serial`.

`parallel`

**Authentication**

`AZURE_SUBSCRIPTION_ID`

Target Azure subscription ID.

`""`

`AZURE_CLIENT_ID`

Client ID of a user-assigned managed identity.

`""`

`AZURE_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the service principal JSON.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault uses the Azure VM run-command extension to launch `NUMBER_OF_WORKERS` IO stress workers on each VM, writing `FILESYSTEM_UTILIZATION_BYTES` GB \(or `FILESYSTEM_UTILIZATION_PERCENTAGE` percent of free space\) to `VOLUME_MOUNT_PATH` for `TOTAL_CHAOS_DURATION` seconds, then terminates the workers and cleans up the stress files.
- Disk read/write throughput on the affected VMs climbs for the duration.
- Application latency on read/write paths grows in proportion to the load.
- Azure Monitor `Disk Read Bytes/sec`, `Disk Write Bytes/sec`, and queue depth reflect the spike.
- After the duration ends, the workers exit, the stress files are cleaned up, and IO returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **VM disk metrics:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_disk_io_time_seconds_total` and assert the spike is observed.
- **Application latency:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a write-heavy endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect Azure Monitor disk metrics.
2. SSH into the VM and run `iostat -x 2` during the chaos window. `%util` should climb and `await` should grow.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod terminates the workers and removes the stress files from `VOLUME_MOUNT_PATH`.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also cleans up.
- **Manual recovery:** SSH into the VM and remove any `stress-*` files left behind under `VOLUME_MOUNT_PATH`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Filesystem space requirement:** The chosen `VOLUME_MOUNT_PATH` must have enough free space; the fault errors out if it does not.
- **Premium SSD bursting:** Bursting credit may mask the impact on small VMs; size `FILESYSTEM_UTILIZATION_BYTES` accordingly.
- **Same-subscription targeting:** A single experiment targets one `AZURE_SUBSCRIPTION_ID`.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Azure instance IO stress fails with No space left on device

`VOLUME_MOUNT_PATH` does not have enough free space. Verify with `df -h` on the VM, then either lower `FILESYSTEM_UTILIZATION_BYTES` or choose a different mount path.

No IO spike visible in Azure Monitor

Azure Monitor metrics aggregate at 1-minute granularity. For short chaos windows, inspect node-level metrics through `iostat` or a Prometheus node exporter scrape. Premium SSD burst credits may also absorb short bursts.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Azure instance CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-cpu-hog.md): Stress CPU instead of disk.
- [Azure instance memory hog](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-memory-hog.md): Stress memory instead of disk.
- [Azure disk loss](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-disk-loss.md): Detach the disk entirely.

| [Previous Azure Instance CPU Hog](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-cpu-hog.md) | [Next Azure Instance Memory Hog](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-memory-hog.md) |

Last updated 12 days ago

Was this helpful?
```bash
az monitor metrics list \

 --resource /subscriptions/<sub>/resourceGroups/<rg>/providers/Microsoft.Compute/virtualMachines/<vm> \

 --metric "Disk Read Bytes,Disk Write Bytes" \

 --interval PT1M
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Azure instance IO stress drives sustained disk read/write IO on the volume mounted at `VOLUME_MOUNT_PATH` of each VM listed in `AZURE_INSTANCE_NAMES` \(in `RESOURCE_GROUP`, subscription `AZURE_SUBSCRIPTION_ID`\) for `TOTAL_CHAOS_DURATION` seconds. The fault writes `FILESYSTEM_UTILIZATION_BYTES` GB \(or `FILESYSTEM_UTILIZATION_PERCENTAGE` percent when set\) across `NUMBER_OF_WORKERS` workers using the Azure VM run-command extension.

Use Azure instance IO stress to test how a workload behaves when the storage subsystem is saturated: whether application latency degrades gracefully, whether write-heavy paths back off correctly, whether IO autoscale \(Premium SSD bursting\) kicks in, and whether monitoring detects the saturation within the alerting SLA.

Property

Value

**Fault ID**

`azure-instance-io-stress`

**Target**

Azure virtual machines

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault stops the IO workers and deletes their files when it ends.