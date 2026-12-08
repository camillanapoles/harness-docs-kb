---
title: "azure-aks-node-down"
path: /resilience-testing/chaos-testing/chaos-faults/azure/azure-aks-node-down.md
depth: 4
in_degree: 3
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Pod rescheduling:** When a percentage of nodes disappear, does the scheduler find homes for affected pods inside the SLA?
- **PodDisruptionBudgets:** Do PodDisruptionBudgets \(PDBs\) honor the budget across the node-down window without serving fewer replicas than required?
- **Cluster autoscaler:** Does the cluster autoscaler add capacity in time when pods become unschedulable?
- **Zone-level resilience:** Targeting a single zone tests how the workload survives losing an entire AZ's worth of nodes.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target AKS cluster:** `AKS_CLUSTER_NAME` exists in `AKS_RESOURCE_GROUP`. `TARGET_NODE_POOL_NAMES` and `TARGET_ZONES` \(empty means all\) refer to existing node pools and zones.
- **Azure credentials available:** A service principal in a Harness file secret, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
- **RBAC granted:** The principal includes the role listed below.

### PermissionsDirect link to heading(permissions)

The Azure principal used by the chaos pod needs the following role on the AKS resource group \(or the auto-generated `MC_<rg>_<cluster>_<region>` resource group that owns the VMSS\).

**Recommended built-in role:** `Virtual Machine Contributor` on the node resource group \(`MC_<rg>_<cluster>_<region>`\).

**Custom role \(minimum actions\):**

Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the combined permissions that cover every Azure fault.

### AuthenticationDirect link to heading(authentication)

The fault authenticates with a service principal file secret in `AZURE_AUTHENTICATION_SECRET`, workload identity, or a managed identity. Go to [Azure fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/azure/authentication.md) to set one up.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Azure AKS node down to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`AKS_CLUSTER_NAME`

Name of the AKS cluster.

`AKS_RESOURCE_GROUP`

Resource group that contains the AKS cluster.

**Selection parameters**

`TARGET_NODE_POOL_NAMES`

Comma-separated list of node pool names to target. Empty means all node pools in the cluster.

`""`

`TARGET_ZONES`

Comma-separated list of availability zones to target \(for example `1,2`\). Empty means all zones.

`""`

`NODE_AFFECTED_PERCENTAGE`

Percentage of matching nodes to deallocate \(0-100\). `0` defaults to all matches.

`0`

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds. Nodes stay deallocated for this period.

`30`

`CHAOS_INTERVAL`

Delay in seconds between successive iterations when running for more than one cycle.

`SEQUENCE`

Order in which multiple nodes are deallocated: `parallel` or `serial`.

`parallel`

**Authentication**

`AZURE_AUTHENTICATION_SECRET`

Identifier of the **File Secret in Harness Secret Manager** that contains the service principal JSON.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault lists VMSS instances backing the AKS cluster in `AKS_RESOURCE_GROUP`, filters by `TARGET_NODE_POOL_NAMES` and `TARGET_ZONES`, picks `NODE_AFFECTED_PERCENTAGE` of the matches, deallocates them via the VMSS API for `TOTAL_CHAOS_DURATION`, then starts them again.
- The selected AKS nodes transition `running` → `deallocated` and stay there for the duration.
- Pods on the affected nodes go to `NotReady`/`Unknown`; the scheduler reschedules them onto healthy nodes \(within PDB constraints\).
- LoadBalancer Services drop the affected backends and shift traffic.
- After the duration ends, the nodes start back, the kubelet re-registers, and pods may rebalance.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Node readiness:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `kubectl get nodes` and assert ready-count is consistent with PDBs.
- **Application availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. List VMSS instances and their state.
2. Inspect AKS nodes from kubectl.
Affected nodes should appear `NotReady` during the chaos window and `Ready` afterwards.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod starts every deallocated VMSS instance.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also starts them.
- **Manual recovery:** Run `az vmss start --resource-group <node-rg> --name <vmss> --instance-ids <id>` for any instance that stayed deallocated.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **VMSS node pools only:** AKS Virtual Machines \(standalone\) node pools are not supported.
- **Single cluster per run:** Each fault run targets one AKS cluster.
- **Cluster autoscaler interaction:** The autoscaler may interpret the deallocation as capacity loss; this is the intended behavior under test.
- **Zone selection:** `TARGET_ZONES` values must match the zone labels reported by `kubectl get nodes --label-columns=topology.kubernetes.io/zone`.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Azure AKS node down fails with AuthorizationFailed

The principal is missing the VMSS `deallocate/action` or `start/action` actions on the node resource group \(`MC_<rg>_<cluster>_<region>`\). Assign `Virtual Machine Contributor` on that resource group, not the AKS resource group. Go to [Azure fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) for the actions each fault needs.

Azure AKS node down selected zero nodes

Verify `TARGET_NODE_POOL_NAMES` matches the actual node pool names with `az aks nodepool list -g <resource-group> --cluster-name <cluster-name> --query '[].name'`. Verify `TARGET_ZONES` values match `kubectl get nodes --label-columns=topology.kubernetes.io/zone`.

Nodes did not become Ready after the experiment ended

Allow up to 5 minutes for kubelet to re-register after the start call. If a node stays `NotReady`, inspect Azure activity log for failed start actions and run `az vmss start` manually.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Azure instance stop](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-stop.md): Stop a named VM instead of a percentage of AKS nodes.
- [Node CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-cpu-hog.md): Stress CPU on a node instead of deallocating it.
- [Node drain](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-drain.md): Cordon and drain a node from inside Kubernetes.

| [Previous Azure Fault Permissions](../../../../resilience-testing/chaos-testing/chaos-faults/azure/permissions.md) | [Next Azure Disk Loss](../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-disk-loss.md) |

Last updated 12 days ago

Was this helpful?
```
{
 "Name": "Harness Chaos AKS Node Down",
 "Actions": [
  "Microsoft.ContainerService/managedClusters/read",
  "Microsoft.ContainerService/managedClusters/agentPools/read",
  "Microsoft.Compute/virtualMachineScaleSets/read",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/read",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/start/action",
  "Microsoft.Compute/virtualMachineScaleSets/virtualMachines/deallocate/action"
 ],
 "AssignableScopes": ["/subscriptions/<SUBSCRIPTION_ID>"]
}
```
```bash
az vmss list-instances --resource-group MC_<rg>_<cluster>_<region> --name <vmss> \

 --query "[].{name:name,powerState:instanceView.statuses[?starts_with(code, 'PowerState/')].code}"
```
```bash
kubectl get nodes -o wide
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Azure AKS node down resolves the VMSS instances backing the AKS cluster `AKS_CLUSTER_NAME` in `AKS_RESOURCE_GROUP` \(limited to `TARGET_NODE_POOL_NAMES` and `TARGET_ZONES`\), selects `NODE_AFFECTED_PERCENTAGE` of them, deallocates them for `TOTAL_CHAOS_DURATION` seconds, then starts them again.

Use Azure AKS node down to test how a workload behaves when AKS nodes disappear: whether the scheduler reschedules pods inside the alerting SLA, whether load balancers fail traffic over, whether ephemeral storage is preserved correctly, and whether monitoring detects the node failures within the alerting SLA.

Property

Value

**Fault ID**

`azure-aks-node-down`

**Target**

AKS node pool instances

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except AKS node pools of standalone VMs

**Reversible**

Yes. The fault starts the deallocated scale set instances again when it ends.