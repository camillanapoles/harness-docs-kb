---
title: "vmware-process-kill"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-process-kill.md
depth: 5
in_degree: 5
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Crash resilience:** When a critical PID dies, does the supervisor restart it inside the SLA?
- **Replica absorption:** When one replica's process dies, do peers absorb the traffic inside the SLO budget?
- **Alert fidelity:** Do downstream alerts fire inside the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **vCenter reachable:** The chaos infrastructure can reach `GOVC_URL` over port 443.
- **VMware Tools running on the guest:** Verify with `vmware-toolbox-cmd -v`.
- **Process IDs:** You know the PID\(s\) to kill, or your workload includes a wrapper that reports the PID\(s\) of supervised processes.
- **Sudo permissions:** `VM_USER_NAME` can kill the target PID\(s\) \(process owner or root via `sudo`\).
- **vCenter chaos role:** `GOVC_USERNAME` is mapped to the chaos role per [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md).

### PermissionsDirect link to heading(permissions)

**On vCenter.** Map `GOVC_USERNAME` to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md). The role needs Guest Operations \(Program execution, Modifications, Queries\).

**On the guest OS.** `VM_USER_NAME` must own the target processes or have `sudo` to kill them.

Go to [VMware fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) for the combined permissions that cover every VMware fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to vCenter with `GOVC_USERNAME` and `GOVC_PASSWORD`, and to the guest with `VM_USER_NAME` and `VM_PASSWORD`. Go to [VMware fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store them.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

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

`PROCESS_IDS`

Comma-separated list of PIDs to kill on the target VM.

**Chaos**

`FORCE`

If `true`, send `SIGKILL` instead of `SIGTERM`.

`false`

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds.

`30`

`VERIFICATION_WINDOW`

Time window in seconds after the kill during which the fault verifies the outcome.

`10`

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

The fault authenticates to vCenter, opens a Guest Operations session on `VM_NAME` as `VM_USER_NAME`, sends `SIGTERM` \(or `SIGKILL` when `FORCE=true`\) to each PID in `PROCESS_IDS`, waits `VERIFICATION_WINDOW` seconds, and reports success once every targeted PID is gone.
- Each PID in `PROCESS_IDS` receives the kill signal.
- A supervisor \(`systemd`, `supervisord`, `runit`\) typically respawns the process inside its own restart policy.
- Application metrics may dip while the process restarts; replicas may absorb traffic if the workload is clustered.
- After the duration ends, the fault exits without further action; supervised processes are expected to be running normally.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Process up:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `pgrep -x <name>` and assert the process is back inside the SLA.
- **Workload health:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. SSH into the VM during the chaos window.
The PID should briefly disappear and be replaced by a new PID for the same command when the supervisor restarts it.
2. Inspect the supervisor log.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its own change when it ends, but not everything it disrupted. Observe the following cases:
- **End of duration:** The fault does not restart processes. Recovery depends on the guest's process supervisor or the user's manual intervention.
- **Supervised processes:** The supervisor restarts them automatically.
- **Unsupervised processes:** Restart them manually \(`sudo systemctl start <unit>` or your own runner\).
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also stops further iterations of the fault.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **PID-based:** The fault targets exact PIDs, not process names. If the workload's PID changes between iterations, you must look up the new PID.
- **No auto-restart:** The fault does not restart killed processes; supervision is the user's responsibility.
- **VMware Tools required:** Without VMware Tools, the fault cannot run.
- **Single VM per run:** Each fault run targets one `VM_NAME`.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VMware process kill fails with no such process

The PIDs in `PROCESS_IDS` may have changed since you looked them up. SSH into the VM, look up the current PIDs \(`pgrep <name>`\), update `PROCESS_IDS`, and retry.

Process did not restart after VMware process kill

The fault only kills the process; restart is up to the guest's supervisor. Check `journalctl -u <unit>` and ensure the unit has `Restart=on-failure` \(or similar\) in its systemd unit file.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [VMware service stop](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-service-stop.md): Stop a service \(which the supervisor manages\) instead of killing a PID directly.

| [Previous VMware Network Rate Limit](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-rate-limit.md) | [Next VMware Service Stop](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-service-stop.md) |

Last updated 12 days ago

Was this helpful?
```bash
ps -p <PID>
```
```bash
journalctl -u <unit> -n 50
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware process kill terminates the processes listed in `PROCESS_IDS` \(PIDs\) on the Linux VM `VM_NAME` for `TOTAL_CHAOS_DURATION` seconds, then waits `VERIFICATION_WINDOW` seconds to confirm the outcome. Set `FORCE=true` to send `SIGKILL`; otherwise the fault sends `SIGTERM`. The fault uses VMware Tools \(Guest Operations API\) to act inside the guest as `VM_USER_NAME`.

Use VMware process kill to test how a workload running on a VMware-hosted VM behaves when a critical process is killed: whether the supervisor \(`systemd`, `supervisord`, `runit`\) restarts it inside the SLA, whether replicas absorb the load, whether monitoring detects the regression within the alerting SLA, and whether on-call alerts fire correctly.

Property

Value

**Fault ID**

`vmware-process-kill`

**Target**

Linux VMs on vCenter

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

Linux VMs with VMware Tools in all

**Reversible**

Partial. The fault does not restart the killed processes; a process supervisor such as systemd must.