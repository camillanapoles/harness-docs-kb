---
title: "vmware-memory-hog"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-memory-hog.md
depth: 5
in_degree: 4
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Memory pressure on a vSphere VM:** When RAM utilization climbs, does the OOM killer target the expected process?
- **GC behavior:** Does the JVM/CLR pause for an unacceptable duration under memory pressure?
- **DRS reaction:** Does vSphere DRS migrate the VM to a host with more headroom?
- **Monitoring fidelity:** Do vCenter performance counters and downstream alerts fire inside the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **vCenter reachable:** The chaos infrastructure can reach `GOVC_URL` over port 443.
- **VMware Tools running on the guest:** Verify with `vmware-toolbox-cmd -v` inside the VM.
- **Stress binary installed inside the guest:** Go to to install `stress-ng`.
- **vCenter chaos role:** `GOVC_USERNAME` is mapped to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md).

### PermissionsDirect link to heading(permissions)

**On vCenter.** Map `GOVC_USERNAME` to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md). For this Advanced fault, the role needs:
- Virtual machine → Guest operations → Program execution, Modifications, Queries.

**On the guest OS.** `VM_USER_NAME` must be able to execute the memory stress binary and `pkill`.

Go to [VMware fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) for the combined permissions that cover every VMware fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to vCenter with `GOVC_USERNAME` and `GOVC_PASSWORD`, and to the guest with `VM_USER_NAME` and `VM_PASSWORD`. Go to [VMware fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store them.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add VMware memory hog to an experiment in Chaos Studio.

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

`MEMORY_CONSUMPTION_PERCENTAGE`

Percentage of guest RAM to consume \(0-100\). Ignored when `MEMORY_CONSUMPTION_MEBIBYTES` is set.

`30`

`MEMORY_CONSUMPTION_MEBIBYTES`

Memory to consume in mebibytes. Takes precedence over `MEMORY_CONSUMPTION_PERCENTAGE` when set.

`""`

`NUMBER_OF_WORKERS`

Number of worker processes that hold the memory.

`4`

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds.

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`10`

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

The fault authenticates to vCenter, opens a Guest Operations session on `VM_NAME` as `VM_USER_NAME`, launches `NUMBER_OF_WORKERS` memory-stress workers that hold `MEMORY_CONSUMPTION_PERCENTAGE` percent of RAM \(or `MEMORY_CONSUMPTION_MEBIBYTES` MiB\) for `TOTAL_CHAOS_DURATION` seconds, then stops the workers.
- Available memory on the target VM drops for the duration.
- Workloads with high memory pressure may hit GC pauses, swap, or OOM kill.
- vCenter performance counters \(`mem.usage.average`, `mem.swapout.average`\) reflect the drop.
- After the duration ends, the workers exit and memory returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **VM memory:** Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_memory_MemAvailable_bytes`.
- **Application:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert error rate stays under threshold.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect vCenter Memory performance. In vCenter UI, open the VM → Monitor → Performance, switch to **Memory** view.
2. SSH and run `free -h`. `available` should drop during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod stops the workers via Guest Operations.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also stops the workers.
- **Manual recovery:** SSH into the VM and `sudo pkill -f stress-ng` if any workers survived.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **OOM risk:** Setting `MEMORY_CONSUMPTION_PERCENTAGE` close to 100 may OOM-kill critical processes; start conservatively.
- **Swap behavior varies:** Guest swap configuration affects behavior; pages may swap instead of OOM.
- **VMware Tools required:** Without VMware Tools, the fault cannot run.
- **Single VM per run:** Each fault run targets one `VM_NAME`.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VMware memory hog fails with VMware Tools not running

The Guest Operations API requires VMware Tools to be installed and running on the target VM. Install or restart `open-vm-tools` or VMware Tools on the guest and retry.

VM became unresponsive during VMware memory hog

If `MEMORY_CONSUMPTION_PERCENTAGE` was very high, the OOM killer may have terminated VMware Tools or SSH. Power-cycle the VM through vCenter \(or use an ESXi reset\) and reduce `MEMORY_CONSUMPTION_PERCENTAGE`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [VMware CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-cpu-hog.md): Stress CPU instead of memory.
- [VMware IO stress](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-io-stress.md): Stress disk IO instead of memory.

| [Previous VMware IO Stress](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-io-stress.md) | [Next VMware Network Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-latency.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware memory hog consumes `MEMORY_CONSUMPTION_PERCENTAGE` percent of RAM \(or `MEMORY_CONSUMPTION_MEBIBYTES` mebibytes when set\) through `NUMBER_OF_WORKERS` worker processes on the Linux VM `VM_NAME` for `TOTAL_CHAOS_DURATION` seconds, then stops the workers. The fault uses VMware Tools \(Guest Operations API\) to run the stress workload inside the guest as `VM_USER_NAME`.

Use VMware memory hog to test how a workload on a VMware-hosted VM behaves when memory headroom shrinks: whether the OOM killer fires on the right process, whether GC-heavy applications pause, whether vSphere DRS reacts, and whether monitoring detects the saturation within the alerting SLA.

Property

Value

**Fault ID**

`vmware-memory-hog`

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