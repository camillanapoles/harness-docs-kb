---
title: "azure-instance-stop"
path: /resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-stop.md
depth: 4
in_degree: 8
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **VM disappears:** When the target VM deallocates, do load balancers fail traffic over inside the SLA?
- **VMSS recovery:** Does the scale set recreate the deallocated instance with the expected boot time?
- **AKS node-down handling:** If the VM is an AKS worker, does the cluster drain pods and reschedule them on healthy nodes?
- **Monitoring fidelity:** Do alerts on `Microsoft.Compute/virtualMachines/Availability`, instance count, and end-to-end availability fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target VMs reachable:** Each entry in `AZURE_INSTANCE_NAMES` exists in `RESOURCE_GROUP` inside `AZURE_SUBSCRIPTION_ID`.
- **VM in**`running`**state:** The fault refuses to deallocate a VM that is already `stopped` or `deallocated`.
- **Azure credentials available:** A service principal in a Harness file secret, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
- **RBAC granted:** The principal includes the role listed below.

### PermissionsDirect link to heading(permissions)

The Azure principal used by the chaos pod \(service principal, workload identity, or managed identity\) needs the following role on the target resource group or subscription.

**Recommended built-in role:** `Virtual Machine Contributor`

**Custom role \(minimum actions\):**

Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the combined permissions that cover every Azure fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a service principal file secret in `AZURE_AUTHENTICATION_SECRET`, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Azure instance stop to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`AZURE_INSTANCE_NAMES`

Comma-separated list of VM names \(for example `vm-1,vm-2`\).

`RESOURCE_GROUP`

Resource group that contains the VMs.

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds. The VMs stay deallocated for this period.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SCALE_SET`

Set to `enable` when the VMs belong to a Virtual Machine Scale Set. Otherwise leave empty.

`""`

`SEQUENCE`

Order in which multiple instances are stopped: `parallel` or `serial`.

`parallel`

**Authentication**

`AZURE_SUBSCRIPTION_ID`

Target Azure subscription ID. Required when using workload identity or managed identity.

`""`

`AZURE_CLIENT_ID`

Client ID of a user-assigned managed identity \(only if you have multiple identities attached\).

`""`

`AZURE_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the service principal JSON.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault calls the Azure Resource Manager API to deallocate each VM in `AZURE_INSTANCE_NAMES` \(in `RESOURCE_GROUP`\), waits for `TOTAL_CHAOS_DURATION` seconds, then starts the VMs again.
- The target VMs transition `running` → `stopping` → `deallocated` and stay there for `TOTAL_CHAOS_DURATION`.
- For AKS worker nodes: pods on the node go to `NotReady`/`Unknown`, then the scheduler reschedules them.
- For VMs behind a load balancer: backend health probes fail; traffic shifts to healthy backends.
- After the duration ends, the VMs transition back to `running`.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Instance state:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `az vm get-instance-view -g <rg> -n <vm> --query 'instanceView.statuses[?starts_with(code, ''PowerState/'')].code'` and assert the state changed.
- **Application availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the user-visible endpoint behind the load balancer.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect VM power state with `az`.
The state should be `PowerState/deallocated` during the chaos window and `PowerState/running` afterwards.
2. Inspect Azure activity log.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod calls `start` on every targeted VM.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also calls `start`.
- **Manual recovery:** If the chaos pod exited before restart, run `az vm start --resource-group <rg> --name <vm>` manually.
- **Workload recovery:** Boot time depends on the OS image and init scripts; AKS node `Ready` transitions usually complete within 2-3 minutes.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Same-subscription targeting:** A single experiment targets one `AZURE_SUBSCRIPTION_ID`.
- **Resource group scope:** All entries in `AZURE_INSTANCE_NAMES` must be in `RESOURCE_GROUP`.
- **Spot VMs:** Azure may not start back evicted Spot VMs automatically.
- **VMSS instance IDs:** When `SCALE_SET=enable`, entries in `AZURE_INSTANCE_NAMES` are VMSS instance IDs \(`0`, `1`, ...\), not VM names.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Azure instance stop fails with AuthorizationFailed

The Azure principal used by the chaos pod is missing `Microsoft.Compute/virtualMachines/deallocate/action` or `Microsoft.Compute/virtualMachines/start/action`. Assign the `Virtual Machine Contributor` role \(or a custom role with the required actions\) on the target resource group or subscription. Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the actions each fault needs.

Azure instance stop fails with ResourceNotFound

Confirm each VM name in `AZURE_INSTANCE_NAMES` exists in `RESOURCE_GROUP` with `az vm list -g <resource-group> --query '[].name'`. Confirm `AZURE_SUBSCRIPTION_ID` matches the subscription that owns the resource group.

VMs stayed deallocated after the experiment ended

If the chaos pod exited before start, run `az vm start --resource-group <resource-group> --name <vm-name>` manually. For VMSS instances, run `az vmss start --resource-group <resource-group> --name <vmss-name> --instance-ids <instance-id>`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Azure AKS node down](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-aks-node-down.md): Deallocate AKS VMSS nodes selected by node pool or zone.
- [Azure disk loss](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-disk-loss.md): Detach disks instead of stopping VMs.
- [Azure web app stop](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-web-app-stop.md): Stop an App Service web app instead of a VM.

| [Previous Azure Instance Memory Hog](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-memory-hog.md) | [Next Azure Service Bus Queue State Change](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-service-bus-queue-state-change.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Name": "Harness Chaos VM Stop",
 "Actions": [
  "Microsoft.Compute/virtualMachines/read",
  "Microsoft.Compute/virtualMachines/start/action",
  "Microsoft.Compute/virtualMachines/deallocate/action",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/read",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/start/action",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/deallocate/action"
 ],
 "AssignableScopes": ["/subscriptions/<SUBSCRIPTION_ID>"]
}
```
```bash
az vm get-instance-view --resource-group <rg> --name <vm> \

 --query "instanceView.statuses[?starts_with(code, 'PowerState/')].code"
```
```bash
az monitor activity-log list --resource-group <rg> --max-events 20 \

 --query "[?contains(operationName.value,'deallocate')]"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Azure instance stop stops \(deallocates\) one or more Virtual Machines listed in `AZURE_INSTANCE_NAMES` \(in `RESOURCE_GROUP`, subscription `AZURE_SUBSCRIPTION_ID`\) for `TOTAL_CHAOS_DURATION` seconds, then starts them again. When `SCALE_SET=enable`, the fault deallocates VMSS instances; the scale set's auto-recovery decides whether to bring them back.

Use Azure instance stop to test how a workload behaves when a VM disappears: whether load balancers shift traffic, whether VMSS auto-healing recreates the instance inside the alerting SLA, whether AKS node-down handling reschedules pods, and whether monitoring detects the outage within the alerting SLA.

Property

Value

**Fault ID**

`azure-instance-stop`

**Target**

Azure VMs and scale set instances

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault starts the VMs again when it ends.