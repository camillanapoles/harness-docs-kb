---
title: "azure-instance-cpu-hog"
path: /resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-cpu-hog.md
depth: 4
in_degree: 3
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **CPU pressure:** When CPU utilization climbs, does application latency stay inside the SLA?
- **Autoscaling fidelity:** Does VMSS autoscale, AKS HPA, or App Service autoscale add capacity inside the alerting SLA?
- **OS scheduling:** Do critical processes \(kubelet, agent daemons\) keep getting CPU during the saturation window?
- **Monitoring fidelity:** Do alerts on `Percentage CPU` in Azure Monitor fire inside the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target VMs reachable:** Each entry in `AZURE_INSTANCE_NAMES` exists in `RESOURCE_GROUP` and is in `running` state.
- **VM Agent and run-command enabled:** The Azure VM Agent must be running on the target VM and the run-command extension must be reachable.
- **Azure credentials available:** A service principal in a Harness file secret, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
- **RBAC granted:** The principal includes the role listed below.

### PermissionsDirect link to heading(permissions)

The Azure principal used by the chaos pod needs the following role on the target resource group or subscription.

**Recommended built-in role:** `Virtual Machine Contributor`

**Custom role \(minimum actions\):**

Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the combined permissions that cover every Azure fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a service principal file secret in `AZURE_AUTHENTICATION_SECRET`, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Azure instance CPU hog to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`AZURE_INSTANCE_NAMES`

Comma-separated list of VM names.

`RESOURCE_GROUP`

Resource group that contains the VMs.

**Stress parameters**

`CPU_CORES`

Number of CPU cores to stress. Ignored when `CPU_LOAD > 0`.

`500`

`CPU_LOAD`

Target CPU utilization percentage \(0-100\). Set to `0` to saturate `CPU_CORES` instead.

`0`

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

The fault uses the Azure VM run-command extension to launch a CPU stress workload on each VM in `AZURE_INSTANCE_NAMES`, driving utilization to `CPU_LOAD` percent across `CPU_CORES` cores for `TOTAL_CHAOS_DURATION` seconds, then terminates the workload.
- CPU utilization on the affected VMs climbs to `CPU_LOAD` percent \(or saturates `CPU_CORES` cores\) for the duration.
- Application latency increases proportionally to the load.
- Azure Monitor `Percentage CPU` reflects the spike.
- After the duration ends, the stress workload exits and CPU utilization returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **CPU on the VM:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_cpu_seconds_total` \(Linux\) or `windows_cpu_time_total` \(Windows\) and assert the spike is observed.
- **Application latency:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint and assert p95 stays inside the SLA.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect Azure Monitor CPU metric.
You should see the spike during the chaos window.
2. SSH into the VM and run `top`. The stress process should be visible during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod terminates the stress workload via run-command.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also terminates the workload.
- **Manual recovery:** SSH into the VM and kill the stress process if it survived.
- **Workload recovery:** Latency returns to baseline within seconds once stress stops.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **VM Agent dependency:** The Azure VM Agent and run-command extension must be running on the target VM.
- **Same-subscription targeting:** A single experiment targets one `AZURE_SUBSCRIPTION_ID`.
- `CPU_LOAD`**and**`CPU_CORES`**:** `CPU_LOAD > 0` applies to all available cores; `CPU_LOAD=0` saturates exactly `CPU_CORES` cores.
- **OS guest dependency:** Stress runs inside the guest OS; OS limits \(cgroups, ulimits\) apply.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Azure instance CPU hog fails with run-command failed

The Azure VM Agent must be running and the run-command extension must be installed. Verify with `az vm get-instance-view -g <resource-group> -n <vm-name> --query 'instanceView.vmAgent.statuses'`. Reinstall the VM Agent if the status is not `Ready`.

Azure instance CPU hog fails with AuthorizationFailed

The Azure principal is missing `Microsoft.Compute/virtualMachines/runCommand/action`. Assign `Virtual Machine Contributor` \(or a custom role with the `runCommand` action\) on the target resource group or subscription. Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the actions each fault needs.

CPU spike not visible in Azure Monitor

Azure Monitor metrics aggregate at 1-minute granularity. For short chaos windows, inspect node-level metrics through the OS \(`top` or Windows Task Manager\) or a Prometheus node exporter scrape.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Azure instance memory hog](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-memory-hog.md): Stress memory instead of CPU.
- [Azure instance IO stress](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-io-stress.md): Stress disk IO instead of CPU.
- [Azure instance stop](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-stop.md): Stop the VM instead of stressing it.

| [Previous Azure Disk Loss](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-disk-loss.md) | [Next Azure Instance IO Stress](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-io-stress.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Name": "Harness Chaos VM Stress",
 "Actions": [
  "Microsoft.Compute/virtualMachines/read",
  "Microsoft.Compute/virtualMachines/runCommand/action",
  "Microsoft.Compute/virtualMachines/runCommands/read",
  "Microsoft.Compute/virtualMachines/runCommands/write",
  "Microsoft.Compute/virtualMachines/runCommands/delete",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/runCommand/action"
 ],
 "AssignableScopes": ["/subscriptions/<SUBSCRIPTION_ID>"]
}
```
```bash
az monitor metrics list \

 --resource /subscriptions/<sub>/resourceGroups/<rg>/providers/Microsoft.Compute/virtualMachines/<vm> \

 --metric "Percentage CPU" \

 --interval PT1M
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Azure instance CPU hog drives CPU utilization to `CPU_LOAD` percent \(or saturates `CPU_CORES` cores when `CPU_LOAD=0`\) on each VM listed in `AZURE_INSTANCE_NAMES` \(in `RESOURCE_GROUP`, subscription `AZURE_SUBSCRIPTION_ID`\) for `TOTAL_CHAOS_DURATION` seconds. The fault runs a stress workload inside the target VM via the Azure VM run-command extension, then terminates it when the duration ends.

Use Azure instance CPU hog to test how a workload behaves when compute headroom shrinks: whether latency stays inside the SLA, whether the OS throttles correctly, whether autoscaling responds, and whether monitoring detects CPU saturation within the alerting SLA.

Property

Value

**Fault ID**

`azure-instance-cpu-hog`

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