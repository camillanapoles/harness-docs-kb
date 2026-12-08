---
title: "windows-disk-stress"
path: /resilience-testing/chaos-testing/chaos-faults/windows/windows-disk-stress.md
depth: 4
in_degree: 2
out_degree: 8
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **IO pressure on a Windows VM:** When disk throughput saturates, does application latency stay inside the SLA?
- **Database resilience:** Does the database queue writes correctly when fsync latency spikes?
- **Page-file impact:** Does the workload survive when the page-file disk slows down?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Windows chaos infrastructure:** The `WindowsChaosInfrastructure` service is running on the target VM and the infrastructure shows as **Connected** in Harness. Go to [Windows infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/windows.md) to install it.
- **User privileges:** Disk stress is an Advanced fault and requires administrator user.
- **Free space:** `DISK_PATH` has enough free space to absorb `MEMORY_CONSUMPTION` MB of writes per worker.

### PermissionsDirect link to heading(permissions)

The fault is classified as **Advanced**. The Windows chaos infrastructure must be installed with administrator privileges and the fault must run as an administrator user.

Go to [Windows fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/windows/permissions.md) for the combined permissions that cover every Windows fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault as a Go duration string \(for example `30s`\).

`30s`

`MEMORY_CONSUMPTION`

Amount of data each worker writes in MB.

`1024`

`BLOCK_SIZE_IN_KILOBYTES`

Block size used to fill the disk in KB.

`50`

`WRITE_PERCENTAGE`

Percentage of operations that are writes \(0-100\). The remainder are reads.

`100`

`NUMBER_OF_WORKERS`

Number of IO worker processes.

`2`

`DISK_PATH`

Path on the Windows VM where workers write.

`C:\`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The Windows chaos infrastructure on the target VM launches `NUMBER_OF_WORKERS` IO workers that read/write `MEMORY_CONSUMPTION` MB under `DISK_PATH` in `BLOCK_SIZE_IN_KILOBYTES` KB blocks \(with `WRITE_PERCENTAGE` percent writes\) for `DURATION`, then stops the workers and removes the scratch files.
- Disk read/write throughput on `DISK_PATH` saturates.
- Application IO latency may rise.
- Performance Monitor `PhysicalDisk\Avg. Disk Queue Length` reflects the activity.
- After the duration ends, the workers exit and the scratch files are removed.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Disk IO:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on Windows Exporter `windows_logical_disk_*` metrics.
- **Application:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md).
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Open Resource Monitor → Disk. You should see the chaos worker process writing to `DISK_PATH` at the configured throughput during the window.
2. Run `Get-Counter '\PhysicalDisk(*)\Avg. Disk Queue Length' -Continuous` in PowerShell. Queue length on the target disk should rise during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The Windows chaos infrastructure stops the workers and removes the scratch files.
- **Abort the experiment early:** Stopping the experiment also stops the workers and cleans up.
- **Manual recovery:** Delete any leftover scratch files under `DISK_PATH` if cleanup failed.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Disk full risk:** Setting `MEMORY_CONSUMPTION` \* `NUMBER_OF_WORKERS` close to free space can fill the disk before the fault ends.
- **System drive risk:** Stressing the system drive \(`C:\`\) can affect the OS itself; consider using a non-system drive.
- **Administrator required:** This is an Advanced fault and requires the Windows chaos infrastructure to run as administrator.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows disk stress fails with not enough space on disk

`DISK_PATH` does not have enough free space for `MEMORY_CONSUMPTION * NUMBER_OF_WORKERS`. Check free space \(`Get-PSDrive`\) and either reduce the request or target a roomier disk.

Windows disk stress fails with access denied

The Windows chaos infrastructure must be installed and running with administrator privileges for advanced faults like Windows disk stress. Reinstall the infrastructure as administrator and retry. Go to [Windows fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/windows/permissions.md) to check which faults need an administrator.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows CPU stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-cpu-stress.md): Stress CPU instead of disk IO.
- [Windows memory stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-memory-stress.md): Stress memory instead of disk IO.

| [Previous Windows CPU Stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-cpu-stress.md) | [Next Windows Memory Stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-memory-stress.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows disk stress drives disk IO on the target Windows VM by running `NUMBER_OF_WORKERS` IO worker processes that write `MEMORY_CONSUMPTION` MB to `DISK_PATH` \(in `BLOCK_SIZE_IN_KILOBYTES` KB blocks with `WRITE_PERCENTAGE` percent writes\) for `DURATION`, then stops the workers and cleans up the scratch files. The fault runs through the Windows chaos infrastructure service on the target VM.

Use Windows disk stress to test how a workload on a Windows VM behaves when storage throughput is saturated: whether IO latency stays inside the SLA, whether databases queue writes correctly, and whether monitoring detects the saturation within the alerting SLA.

Property

Value

**Fault ID**

`windows-disk-stress`

**Target**

Windows VMs

**Failure type**

Resource

**Chaos infrastructure**

Windows

**Supported environments**

All

**Reversible**

Yes. The fault stops the IO workers and deletes their files when it ends.