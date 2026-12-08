---
title: "windows-cpu-stress"
path: /resilience-testing/chaos-testing/chaos-faults/windows/windows-cpu-stress.md
depth: 4
in_degree: 4
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **CPU pressure on a Windows VM:** When CPU utilization climbs, does application latency stay inside the SLA?
- **Cluster failover:** Does a Windows Failover Cluster move workloads off a hot node correctly?
- **Monitoring fidelity:** Do Performance Monitor counters and downstream alerts fire inside the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Windows chaos infrastructure:** The `WindowsChaosInfrastructure` service is running on the target VM and the infrastructure shows as **Connected** in Harness. Go to [Windows infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/windows.md) to install it.
- **User privileges:** Basic faults run as a non-administrator user; advanced faults require an administrator. CPU stress is a Basic fault.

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

`CPU_CORES`

Number of CPU cores to stress. `0` means all available cores.

`0`

`CPU_PERCENTAGE`

Target CPU utilization percentage per stressed core \(0-100\).

`50`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The Windows chaos infrastructure on the target VM launches a CPU stress workload that drives `CPU_CORES` cores to `CPU_PERCENTAGE` percent for `DURATION`, then stops the workload.
- CPU utilization on the target VM climbs to `CPU_PERCENTAGE` on `CPU_CORES` cores for the duration.
- Application latency may grow in proportion to the load.
- Performance Monitor `Processor(_Total)\% Processor Time` reflects the spike.
- After the duration ends, the stress workload exits and CPU utilization returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **VM CPU:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on Windows Exporter `windows_cpu_time_total`.
- **Application latency:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Open Task Manager → Performance → CPU on the target VM. You should see a spike during the chaos window matching `CPU_PERCENTAGE`.
2. Run `Get-Counter '\Processor(_Total)\% Processor Time' -Continuous` in PowerShell. Utilization should match `CPU_PERCENTAGE` during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The Windows chaos infrastructure stops the stress workload.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also stops the workload.
- **Manual recovery:** Open Task Manager → Details and end the chaos process if it survived \(rare\).
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Single VM per run:** Each fault run targets the VM where the Windows chaos infrastructure runs. Use multiple infrastructure installations to fan out.
- **Process scheduler dependent:** Final utilization depends on the Windows scheduler and existing load.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows CPU stress has no observable effect

Confirm the Windows chaos infrastructure service is running on the VM \(`Get-Service -Name WindowsChaosInfrastructure`\). Confirm `CPU_PERCENTAGE` is high enough to be visible above the workload's normal usage.

Windows CPU stress fails to start

Inspect the Windows chaos infrastructure logs on the VM \(default `C:\HCE\logs`\). Go to for what each log file holds. Common causes are missing administrator privileges during the install or an outdated infrastructure version.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows memory stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-memory-stress.md): Stress memory instead of CPU.
- [Windows disk stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-disk-stress.md): Stress disk instead of CPU.

| [Previous Windows Blackhole Chaos](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-blackhole-chaos.md) | [Next Windows Disk Stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-disk-stress.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows CPU stress drives CPU utilization to `CPU_PERCENTAGE` percent across `CPU_CORES` cores on the target Windows VM for `DURATION`, then stops the stress workload. The fault runs through the Windows chaos infrastructure service on the target VM \(no remote credentials needed at fault time\).

Use Windows CPU stress to test how a workload on a Windows VM behaves when compute headroom shrinks: whether latency stays inside the SLA, whether the OS scheduler keeps critical processes responsive, whether autoscaling reacts correctly, and whether monitoring detects CPU saturation within the alerting SLA.

Property

Value

**Fault ID**

`windows-cpu-stress`

**Target**

Windows VMs

**Failure type**

Resource

**Chaos infrastructure**

Windows

**Supported environments**

All

**Reversible**

Yes. The fault stops the stress workload when it ends.