---
title: "vmware-cpu-hog"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-cpu-hog.md
depth: 5
in_degree: 4
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **CPU pressure on a vSphere VM:** When CPU utilization climbs, does application latency stay inside the SLA?
- **DRS migration:** Does vSphere DRS migrate the VM to a less-loaded host when sustained CPU pressure persists?
- **Co-tenant impact:** Do other VMs on the same ESXi host degrade because of the CPU steal time?
- **Monitoring fidelity:** Do vCenter performance counters and downstream alerts fire inside the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **vCenter reachable:** The chaos infrastructure can reach `GOVC_URL` over port 443.
- **VMware Tools running on the guest:** Verify with `vmware-toolbox-cmd -v` inside the VM.
- **Stress binary installed inside the guest:** Go to to install `stress-ng`.
- **vCenter chaos role:** The vCenter user \(`GOVC_USERNAME`\) is mapped to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md).

### PermissionsDirect link to heading(permissions)

Two layers of permissions apply.

**On vCenter.** Map `GOVC_USERNAME` to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md). For this Basic fault, the role needs at minimum:
- Virtual machine → Guest operations → Program execution, Modifications, Queries.

**On the guest OS.** `VM_USER_NAME` must be able to execute the CPU stress binary and \(on abort\) run `pkill`. For non-root accounts, configure `sudo` for the stress binary if needed.

Go to [VMware fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) for the combined permissions that cover every VMware fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to vCenter with `GOVC_USERNAME` and `GOVC_PASSWORD`, and to the guest with `VM_USER_NAME` and `VM_PASSWORD`. Go to [VMware fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store them.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add VMware CPU hog to an experiment in Chaos Studio.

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

`CPU_CORES`

Number of CPU cores to stress.

`2`

`CPU_LOAD`

Target CPU utilization percentage per stressed core \(0-100\).

`100`

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`10`

`SEQUENCE`

Order in which multiple targets are stressed: `parallel` or `serial`.

`parallel`

**Authentication**

`GOVC_URL`

vCenter server URL \(without scheme\), for example `vcenter.example.com`.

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

The fault authenticates to vCenter \(`GOVC_URL`\), opens a Guest Operations session on `VM_NAME` as `VM_USER_NAME`, launches a CPU stress workload that targets `CPU_CORES` at `CPU_LOAD` percent for `TOTAL_CHAOS_DURATION` seconds, then terminates the workload.
- CPU utilization on the target VM climbs to `CPU_LOAD` percent on `CPU_CORES` cores for the duration.
- Application latency may grow in proportion to the load.
- vCenter performance counters \(`cpu.usage.average`\) reflect the spike on the VM and may show steal time impact on co-tenant VMs.
- After the duration ends, the stress workload exits and CPU utilization returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **VM CPU:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_cpu_seconds_total` from a node exporter inside the VM.
- **Application latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect vCenter performance counters. In vCenter UI, open the VM → Monitor → Performance, switch to **CPU** view. You should see a spike during the chaos window.
2. SSH into the VM and run `top`. The stress process should be visible during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops the stress workload through Guest Operations.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also stops the workload.
- **Manual recovery:** SSH into the VM and `sudo pkill -f stress-ng` if the workload survived.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **VMware Tools required:** Without VMware Tools, vCenter cannot inject the workload.
- **Guest user privileges:** If `VM_USER_NAME` cannot run the stress binary, the fault errors out.
- **Single VM per run:** Each fault run targets one `VM_NAME`. Use multiple experiments to fan out.
- **ESXi co-tenant impact:** Aggressive `CPU_LOAD` on `CPU_CORES` close to the VM's vCPU count can affect co-tenants; size conservatively in production.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VMware CPU hog fails with VMware Tools not running

The Guest Operations API requires VMware Tools to be installed and running on the target VM. Install or restart `open-vm-tools` or VMware Tools on the guest and retry.

VMware CPU hog fails with authentication failure

Verify `GOVC_URL`, `GOVC_USERNAME`, and `GOVC_PASSWORD` against vCenter, and `VM_USER_NAME` and `VM_PASSWORD` against the guest. For self-signed vCenter certificates, set `GOVC_INSECURE=true`.

No CPU spike visible after starting the fault

Confirm the stress binary is installed inside the guest. SSH into the VM and run `which stress-ng`. If it is missing, go to to install it.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [VMware memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-memory-hog.md): Stress memory instead of CPU.
- [VMware IO stress](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-io-stress.md): Stress disk IO instead of CPU.
- [VMware VM power off](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/vcenter/vmware-vm-poweroff.md): Power off the VM entirely.

| [Previous Linux VMs](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux.md) | [Next VMware DNS Chaos](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-dns-chaos.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware CPU hog drives CPU utilization to `CPU_LOAD` percent across `CPU_CORES` cores on the Linux VM `VM_NAME` \(hosted in vCenter\) for `TOTAL_CHAOS_DURATION` seconds, then stops the stress workload. The fault uses VMware Tools \(Guest Operations API\) to run the stress workload inside the guest as `VM_USER_NAME` and reverts cleanly at the end.

Use VMware CPU hog to test how a workload on a VMware-hosted VM behaves when compute headroom shrinks: whether latency stays inside the SLA, whether the OS scheduler keeps critical processes responsive, whether vSphere DRS responds correctly, and whether monitoring detects CPU saturation within the alerting SLA.

Property

Value

**Fault ID**

`vmware-cpu-hog`

**Target**

Linux VMs on vCenter

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

Linux VMs with VMware Tools in all

**Reversible**

Yes. The fault stops the stress workers through Guest Operations when it ends.