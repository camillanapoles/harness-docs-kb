---
title: "vmware-vm-poweroff-by-name"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/vcenter/vmware-vm-poweroff-by-name.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **VM disappearance:** When a VM is powered off, do replicas absorb the load inside the SLO budget?
- **Health-check fidelity:** Does the load balancer detect the unhealthy VM inside the failover SLA?
- **Stateful workloads:** Does a clustered stateful workload \(database, message broker\) recover correctly when one node disappears?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **vCenter reachable:** The chaos infrastructure can reach `GOVC_URL` over port 443.
- **VM names known:** You know the exact name of each VM you want to power off \(as it appears in vCenter\).
- **vCenter chaos role:** The vCenter user \(`GOVC_USERNAME`\) is mapped to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md), including Virtual Machine → Interaction → Power Off and Power On.

### PermissionsDirect link to heading(permissions)

The fault is classified as **Basic**. Map `GOVC_USERNAME` to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md). The role needs at minimum:
- Virtual machine → Interaction → Power Off
- Virtual machine → Interaction → Power On

Go to [VMware fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) for the combined permissions that cover every VMware fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to vCenter with `GOVC_USERNAME` and `GOVC_PASSWORD`. Go to [VMware fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store them.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Required**

Tunable

Description

Default

`VM_NAMES`

Comma-separated list of target VM names as they appear in vCenter.

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds. The VMs stay powered off for this period.

`30`

`CHAOS_INTERVAL`

Delay in seconds between iterations when running for more than one cycle.

`SEQUENCE`

`parallel` \(power off all listed VMs at once\) or `serial` \(power off one VM at a time\).

`parallel`

**Authentication**

`GOVC_URL`

vCenter server URL or hostname.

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

The fault authenticates to vCenter \(`GOVC_URL`\), resolves each name in `VM_NAMES` to a VM, powers each VM off \(in `parallel` or `serial` per `SEQUENCE`\), waits `TOTAL_CHAOS_DURATION` seconds, then powers them back on.
- Each VM in `VM_NAMES` transitions to `poweredOff` state.
- Workloads on those VMs become unreachable; replicas \(if any\) absorb the load.
- After the duration ends, each VM is powered back on and the guest OS boots up.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **VM power state:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `govc vm.info <vm-name>` and assert the state.
- **Workload health:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint served by other replicas.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect VM power state in vCenter. In vCenter UI, find each VM by name. The state should be `Powered Off` during the chaos window and `Powered On` afterwards.
2. Confirm guest OS recovery. After the fault ends, SSH \(or RDP\) into each VM to confirm the OS booted and the workload restarted.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod powers each VM back on.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers power-on.
- **Manual recovery:** If a VM remains powered off, power it on from vCenter UI or via `govc vm.power -on <vm-name>`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Name uniqueness:** VM names must be unique inside the vCenter inventory. If duplicate names exist, behavior is undefined; use [VMware VM power off \(by MOID\)](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/vcenter/vmware-vm-poweroff.md) instead.
- **Boot time not counted:** Guest OS boot time after power-on is not included in the duration.
- **Hard power off:** This is a hardware-level power off, not a graceful guest shutdown. Workloads must tolerate sudden disappearance.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VMware VM power off \(by name\) fails with VM not found

`VM_NAMES` must match the names exactly as they appear in vCenter. Run `govc find -type m` to enumerate VM names, then update `VM_NAMES`.

VMware VM power off \(by name\) fails with SSL certificate verification failed

If your vCenter uses a self-signed certificate, set `GOVC_INSECURE=true`. For production, trust the vCenter CA in the chaos infrastructure image instead.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [VMware VM power off \(by MOID\)](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/vcenter/vmware-vm-poweroff.md): Power off VMs by Managed Object ID.
- [VMware process kill](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-process-kill.md): Kill a process inside the VM instead of powering off the entire VM.
- [VMware service stop](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-service-stop.md): Stop a service inside the VM instead of powering off the entire VM.

| [Previous VMware VM Power Off \(by MOID\)](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/vcenter/vmware-vm-poweroff.md) | [Next Linux VMs](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware VM power off \(by name\) powers off the VMs whose names are listed in `VM_NAMES` for `TOTAL_CHAOS_DURATION` seconds, then powers them back on. The fault resolves VM names through the ESXi host enumeration and supports running targets in `parallel` or `serial` \(`SEQUENCE`\).

Use VMware VM power off \(by name\) to test how a workload behaves when a VMware VM disappears: whether replicas absorb the load, whether DNS/load-balancer health checks remove the VM cleanly, whether monitoring detects the outage within the alerting SLA, and whether on-call alerts fire correctly. Use this variant when working with VM names is more convenient than tracking Managed Object IDs.

Property

Value

**Fault ID**

`vmware-vm-poweroff-by-name`

**Target**

VMs on vCenter

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault powers the VMs on again when it ends.