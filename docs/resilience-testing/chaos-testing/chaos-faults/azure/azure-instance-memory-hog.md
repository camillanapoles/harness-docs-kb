---
title: "azure-instance-memory-hog"
path: /resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-memory-hog.md
depth: 4
in_degree: 3
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Memory pressure:** When RAM utilization climbs, does the OOM killer target the expected process?
- **GC behavior:** Does the JVM/CLR pause for an unacceptable duration under memory pressure?
- **VMSS autoscale:** Does scale-out trigger correctly on memory metrics?
- **Monitoring fidelity:** Do alerts on `Available Memory Bytes` in Azure Monitor fire inside the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target VMs reachable:** Each entry in `AZURE_INSTANCE_NAMES` exists in `RESOURCE_GROUP` and is in `running` state.
- **VM Agent and run-command enabled:** The Azure VM Agent must be running on the target VM.
- **Azure credentials available:** A service principal in a Harness file secret, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
- **RBAC granted:** The principal includes the role listed below.

### PermissionsDirect link to heading(permissions)

The Azure principal used by the chaos pod needs the following role on the target resource group or subscription.

**Recommended built-in role:** `Virtual Machine Contributor`

**Custom role \(minimum actions\):** The same actions as Azure instance CPU hog apply. Go to to copy the custom role definition.

Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the combined permissions that cover every Azure fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a service principal file secret in `AZURE_AUTHENTICATION_SECRET`, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Azure instance memory hog to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`AZURE_INSTANCE_NAMES`

Comma-separated list of VM names.

`RESOURCE_GROUP`

Resource group that contains the VMs.

**Stress parameters**

`MEMORY_CONSUMPTION`

Memory to consume in MB. Ignored when `MEMORY_PERCENTAGE > 0`.

`500`

`MEMORY_PERCENTAGE`

Target memory utilization percentage \(0-100\). Set to `0` to consume `MEMORY_CONSUMPTION` MB instead.

`0`

`NUMBER_OF_WORKERS`

Number of worker processes that hold the memory.

`1`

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

Target Azure subscription ID. Required when using workload identity or managed identity.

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

The fault uses the Azure VM run-command extension to launch `NUMBER_OF_WORKERS` memory-stress workers on each VM in `AZURE_INSTANCE_NAMES`, holding a total of `MEMORY_CONSUMPTION` MB \(or `MEMORY_PERCENTAGE` percent of RAM\) for `TOTAL_CHAOS_DURATION` seconds, then terminates the workers.
- Available memory drops on the target VMs for the duration.
- Workloads with high memory pressure may hit GC pauses, swap, or OOM kill.
- Azure Monitor `Available Memory Bytes` reflects the drop.
- After the duration ends, the stress workers exit and memory returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **VM memory:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_memory_MemAvailable_bytes` \(Linux\) or `windows_memory_available_bytes` and assert the drop is observed.
- **Application:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert error rate stays under threshold.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect Azure Monitor `Available Memory Bytes`.
2. SSH and run `free -h`. `available` should drop during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod terminates the stress workers.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also terminates the workers.
- **Manual recovery:** SSH into the VM and `pkill -f memory-stress` if the workers survived.
- **Workload recovery:** Memory returns to baseline within seconds; affected applications may need a restart if they swapped or were OOM-killed.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **OOM risk:** Setting `MEMORY_PERCENTAGE` close to 100 may trigger the OOM killer on critical processes; start conservatively.
- **Swap behavior varies:** Linux VMs with swap configured may swap instead of OOM; behavior depends on guest OS settings.
- **Same-subscription targeting:** A single experiment targets one `AZURE_SUBSCRIPTION_ID`.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Azure instance memory hog fails with run-command failed

The Azure VM Agent must be running and reachable. Verify with `az vm get-instance-view -g <resource-group> -n <vm-name> --query 'instanceView.vmAgent.statuses'`. Reinstall the VM Agent if its status is not `Ready`.

VM became unresponsive during Azure instance memory hog

If `MEMORY_PERCENTAGE` was very high \(above 90 percent\), the OOM killer may have terminated the SSH or VM Agent. Restart the VM with `az vm restart -g <resource-group> -n <vm-name>` and reduce `MEMORY_PERCENTAGE`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Azure instance CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-cpu-hog.md): Stress CPU instead of memory.
- [Azure instance IO stress](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-io-stress.md): Stress disk IO instead of memory.

| [Previous Azure Instance IO Stress](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-io-stress.md) | [Next Azure Instance Stop](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-stop.md) |

Last updated 12 days ago

Was this helpful?
```bash
az monitor metrics list \

 --resource /subscriptions/<sub>/resourceGroups/<rg>/providers/Microsoft.Compute/virtualMachines/<vm> \

 --metric "Available Memory Bytes" \

 --interval PT1M
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Azure instance memory hog consumes `MEMORY_CONSUMPTION` MB \(or `MEMORY_PERCENTAGE` percent when set\) of RAM through `NUMBER_OF_WORKERS` worker processes on each VM listed in `AZURE_INSTANCE_NAMES` \(in `RESOURCE_GROUP`, subscription `AZURE_SUBSCRIPTION_ID`\) for `TOTAL_CHAOS_DURATION` seconds. The fault uses the Azure VM run-command extension to launch a stress workload inside the target VM.

Use Azure instance memory hog to test how a workload behaves when memory headroom shrinks: whether the OOM killer fires on the right process, whether GC-heavy applications pause, whether memory-pressure alerts fire inside the SLA, and whether monitoring detects the saturation within the alerting SLA.

Property

Value

**Fault ID**

`azure-instance-memory-hog`

**Target**

Azure virtual machines

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault stops the stress workload through a follow-up run command when it ends.