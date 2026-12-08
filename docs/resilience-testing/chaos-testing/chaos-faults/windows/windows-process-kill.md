---
title: "windows-process-kill"
path: /resilience-testing/chaos-testing/chaos-faults/windows/windows-process-kill.md
depth: 4
in_degree: 1
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Crash resilience:** When a critical process dies, does the service recovery action restart it inside the SLA?
- **Cluster failover:** Does Windows Failover Cluster move workloads off the affected VM when a critical process disappears?
- **Alert fidelity:** Do downstream alerts fire inside the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Windows chaos infrastructure:** The `WindowsChaosInfrastructure` service is running on the target VM and the infrastructure shows as **Connected** in Harness. Go to [Windows infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/windows.md) to install it.
- **Process identifier:** You know the PID or process name to kill.
- **Permissions to kill the process:** The account that runs the Windows chaos infrastructure can terminate the process. System processes require administrator privileges.

### PermissionsDirect link to heading(permissions)

The fault is classified as **Basic**. Killing user-owned processes does not require administrator; killing system or admin-owned processes requires the Windows chaos infrastructure to run as administrator.

Go to [Windows fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/windows/permissions.md) for the combined permissions that cover every Windows fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**One of these is required**

Tunable

Description

Default

`PROCESS_IDS`

Comma-separated list of PIDs to terminate.

`""`

`PROCESS_NAMES`

Comma-separated list of process names to terminate \(without `.exe` suffix\).

`""`

**Chaos**

`DURATION`

Total duration of the fault as a Go duration string \(for example `30s`\).

`30s`

`FORCE`

`enable` to force-kill \(`/F`\); `disable` for a normal close.

`disable`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The Windows chaos infrastructure on the target VM terminates each PID in `PROCESS_IDS` and each process matching `PROCESS_NAMES` for `DURATION`. With `FORCE=enable` the fault uses a forceful terminate; otherwise it requests a normal close.
- Each targeted process is terminated.
- Service Control Manager may restart configured services per their recovery action.
- Replicas \(if any\) absorb traffic during the gap.
- After the duration ends, the fault exits without further action. The fault does not restart killed processes: a process is running again only if Windows Service Recovery or another supervisor restarted it.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Process up:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `Get-Process <name>` and assert success after the SLA.
- **Workload health:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. During the chaos window, on the VM, run `Get-Process <name>` in PowerShell. The process should briefly disappear and \(if a recovery action restarts it\) reappear with a new PID.
2. Inspect Event Viewer → Application logs. You should see entries from Service Control Manager when a service is restarted.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its own change when it ends, but not everything it disrupted. Observe the following cases:
- **End of duration:** The fault does not restart processes. Recovery depends on Windows Service Recovery actions or user intervention.
- **Supervised services:** Windows Service Recovery actions restart them automatically.
- **Unsupervised processes:** Restart them manually or via your management tooling.
- **Abort the experiment early:** Stopping the experiment also stops further iterations of the fault.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **PID changes between iterations:** When a process is restarted, its PID changes. If you target by PID and iterate, you must look up the new PID. Targeting by `PROCESS_NAMES` avoids this.
- **No auto-restart:** The fault does not restart killed processes; supervision is the user's responsibility.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows process kill fails with access denied

The Windows chaos infrastructure's user account may not be able to kill the targeted process. For system or admin-owned processes, reinstall the Windows chaos infrastructure as administrator. Go to [Windows fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/windows/permissions.md) to check which faults need an administrator.

Process killed by Windows process kill does not restart

The fault only kills the process; restart is up to Windows Service Recovery or your own supervisor. Inspect `Services.msc`, open the service's properties, switch to the Recovery tab, and configure Restart on first/second/subsequent failures.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows CPU stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-cpu-stress.md): Stress CPU instead of killing processes.
- [Windows memory stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-memory-stress.md): Stress memory instead of killing processes.

| [Previous Windows Network Loss](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-loss.md) | [Next SSH](../../../../resilience-testing/chaos-testing/chaos-faults/ssh.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows process kill terminates processes on the target Windows VM. You can specify them by PID \(`PROCESS_IDS`\), by name \(`PROCESS_NAMES`\), or by both. Set `FORCE=enable` to terminate forcefully \(`/F` equivalent\); otherwise the fault attempts a normal close. The fault runs through the Windows chaos infrastructure service on the target VM and runs for `DURATION`.

Use Windows process kill to test how a workload running on a Windows VM behaves when a critical process is killed: whether a service recovery action restarts it inside the SLA, whether replicas absorb the load, whether monitoring detects the regression within the alerting SLA, and whether on-call alerts fire correctly.

Property

Value

**Fault ID**

`windows-process-kill`

**Target**

Processes on Windows VMs

**Failure type**

State

**Chaos infrastructure**

Windows

**Supported environments**

All

**Reversible**

Partial. The fault does not restart the killed processes; Windows service recovery or another supervisor must.