---
title: "windows-memory-stress"
path: /resilience-testing/chaos-testing/chaos-faults/windows/windows-memory-stress.md
depth: 4
in_degree: 4
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Memory pressure on a Windows VM:** When RAM utilization climbs, does the workload degrade gracefully?
- **.NET GC behavior:** Does the GC pause for an unacceptable duration under pressure?
- **Page-file growth:** Does the workload survive when Windows starts using the page file aggressively?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Windows chaos infrastructure:** The `WindowsChaosInfrastructure` service is running on the target VM and the infrastructure shows as **Connected** in Harness. Go to [Windows infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/windows.md) to install it.
- **User privileges:** Memory stress is a Basic fault and runs as a non-administrator user.

### PermissionsDirect link to heading(permissions)

The fault is classified as **Basic**. The Windows chaos infrastructure must be installed with administrator privileges; the fault itself can run as a non-administrator user.

Go to [Windows fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/windows/permissions.md) for the combined permissions that cover every Windows fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault as a Go duration string \(for example `30s`, `5m`\).

`30s`

`MEMORY_CONSUMPTION`

Amount of memory to consume in MB. Set to `0` to use `MEMORY_PERCENTAGE` instead.

`0`

`MEMORY_PERCENTAGE`

Percentage of total RAM to consume \(used when `MEMORY_CONSUMPTION=0`\).

`50`

`MODE`

`touch` \(writes to allocated pages\) or `commit` \(allocates without writing\). `touch` exerts real pressure; `commit` is gentler.

`touch`

`MEMORY_STEP_IN_MB`

Memory allocated per step in MB. `0` means a single allocation.

`PACE`

Delay in seconds between allocation steps. `0` means as fast as possible.

`VERBOSITY`

Verbosity of fault logs: `low`, `medium`, or `high`.

`low`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The Windows chaos infrastructure on the target VM allocates `MEMORY_CONSUMPTION` MB \(or `MEMORY_PERCENTAGE` percent of RAM\) using `MODE` semantics in `MEMORY_STEP_IN_MB` chunks every `PACE` seconds, holds the memory for `DURATION`, then releases it.
- Available memory on the target VM drops for the duration.
- Workloads with high memory pressure may hit GC pauses, page-file growth, or out-of-memory errors.
- Performance Monitor `Memory\Available MBytes` reflects the drop.
- After the duration ends, memory is released and returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **VM memory:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `windows_memory_available_bytes` \(Windows Exporter\).
- **Application:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md).
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Open Task Manager → Performance → Memory. "In use" should rise during the chaos window.
2. Run `Get-Counter '\Memory\Available MBytes' -Continuous` in PowerShell. Available MB should drop during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The Windows chaos infrastructure releases the memory.
- **Abort the experiment early:** Stopping the experiment also releases the memory.
- **Manual recovery:** Open Task Manager and end the chaos process if it survived.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **OOM risk:** Setting `MEMORY_PERCENTAGE` close to 100 may push critical processes out of memory or trigger page-file thrashing.
- `touch`**vs**`commit`**:** `commit` does not exert real pressure on most Windows configurations; use `touch` to verify behavior under genuine memory pressure.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows memory stress has no observable effect

If `MODE=commit` and Windows is not committed-memory constrained, the fault may not produce visible pressure. Switch to `MODE=touch`.

VM becomes unresponsive during Windows memory stress

`MEMORY_PERCENTAGE` was likely too high. Reduce it \(start with 30-50%\) and ensure the page file is sized appropriately. Reboot the VM through your cloud or hypervisor console to recover.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows CPU stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-cpu-stress.md): Stress CPU instead of memory.
- [Windows disk stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-disk-stress.md): Stress disk instead of memory.

| [Previous Windows Disk Stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-disk-stress.md) | [Next Windows Network Corruption](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-corruption.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows memory stress consumes `MEMORY_CONSUMPTION` MB \(or `MEMORY_PERCENTAGE` percent of total RAM when `MEMORY_CONSUMPTION=0`\) on the target Windows VM for `DURATION`, then releases the memory. The fault runs through the Windows chaos infrastructure service on the target VM.

Use Windows memory stress to test how a workload on a Windows VM behaves when memory headroom shrinks: whether the OS swaps gracefully, whether GC-heavy applications \(.NET\) pause, and whether monitoring detects the saturation within the alerting SLA.

Property

Value

**Fault ID**

`windows-memory-stress`

**Target**

Windows VMs

**Failure type**

Resource

**Chaos infrastructure**

Windows

**Supported environments**

All

**Reversible**

Yes. The fault releases the memory when it ends.