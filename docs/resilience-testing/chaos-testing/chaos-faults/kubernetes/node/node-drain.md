---
title: "node-drain"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-drain.md
depth: 5
in_degree: 8
out_degree: 13
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **PDB correctness:** Does your PDB stop the drain from evicting too many replicas at once, or is the budget too loose to protect availability?
- **Graceful shutdown:** Do your pods drain in-flight requests, flush in-memory state, and report not-ready within their `terminationGracePeriodSeconds`?
- **StatefulSet rescheduling:** Do StatefulSet pods with PVCs reschedule cleanly on another node, or do they get stuck waiting for volume detach?
- **Topology and anti-affinity:** When pods reschedule, do they spread across zones, racks, or other failure domains as your `topologySpreadConstraints` and anti-affinity rules require?
- **Capacity headroom:** Do the remaining nodes have room for the drained pods, or does the cluster need autoscaling you have not budgeted for?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure is installed in the target cluster, and its pods are not scheduled on the node you plan to drain. If they are evicted with everything else, the fault loses visibility and may fail to uncordon the node. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one.
- **PDBs on critical workloads:** Without a PDB, every replica on the target node can be evicted at the same time. The PDB is the protection the fault tests.
- **Graceful shutdown:** The workloads under test handle `SIGTERM` and flush state within `terminationGracePeriodSeconds`. Otherwise the test measures a forced kill, not a planned drain.
- **Node selection:** You know which node to drain. Name it with `TARGET_NODE`, or select it with `NODE_LABEL`.

### PermissionsDirect link to heading(permissions)

The fault works through the Kubernetes Eviction API rather than on the host, so it needs API permissions to cordon nodes and evict pods, but no host-level access. The fault needs a cluster-scoped install and the , plus these rules, which the least-privilege `ClusterRole` does not include:

Resource \(`apiGroup`\)

Verbs

Why it is needed

`nodes` \(`""`\)

`patch`, `update`

Cordon and uncordon the node by patching `spec.unschedulable`

`pods/eviction` \(`policy`\)

`create`

Issue eviction requests that respect PodDisruptionBudgets

Go to [Kubernetes fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) for the core rules and the YAML to add these.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Node drain to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`TOTAL_CHAOS_DURATION`

Time the node stays cordoned before it is uncordoned, in seconds.

`60`

`FORCE`

When `true`, drains the node even if it runs pods that no controller manages, such as static or mirror pods. When `false`, the drain stops if such pods exist.

`true`

`DRAIN_TIMEOUT`

Time the drain waits for evictions to complete before giving up, in seconds. Equivalent to the `--timeout` flag of `kubectl drain`.

**Targeting**

`TARGET_NODE`

Name of the node to drain.

`""`

`NODE_LABEL`

Label selector, in `key=value` form, used to choose the node when `TARGET_NODE` is not set.

`""`

`NODES_AFFECTED_PERCENTAGE`

Percentage of the nodes matching `NODE_LABEL` to drain, from `0` to `100`. `0` means one node.

`0`

`SEQUENCE`

Order in which multiple nodes are drained: `parallel` \(all at once\) or `serial` \(one after another\). Use `serial` to mimic a rolling upgrade.

`parallel`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

**Without a PDB, every replica on the node is evicted at once**

A drain evicts each pod individually. If no PDB covers the workloads on the target node, all of their replicas on that node can be evicted at the same time. Configure PDBs before you run the fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault cordons the target node, evicts every pod that is not managed by a DaemonSet, and uncordons the node when `TOTAL_CHAOS_DURATION` elapses.

Stage

What happens

Cordon

The node's `spec.unschedulable` is set to `true`. The scheduler stops placing new pods on it; existing pods are not affected yet.

Evict

An eviction request is issued for every non-DaemonSet pod on the node. The API server checks the relevant PDB before allowing each eviction.

Uncordon

At the end of `TOTAL_CHAOS_DURATION`, `spec.unschedulable` is set back to `false` and new pods can be scheduled on the node again.

While the fault runs:
- Each eviction is graceful. The pod receives `SIGTERM` and has up to `terminationGracePeriodSeconds` \(30 seconds by default\) to exit before the kubelet sends `SIGKILL`.
- The pod's controller recreates it on another node. Deployment and ReplicaSet pods go wherever the scheduler finds capacity. A StatefulSet pod waits for the previous pod's PVC to detach, which can add a delay.
- If a PDB cannot allow another disruption, the eviction request returns `429 Too Many Requests`. The chaos infrastructure retries, and the pod keeps running until the PDB allows the eviction.
- Pods with `hostPath` storage, local persistent volumes, or node affinity that pins them to the target node cannot reschedule. They stay `Pending` until the node is uncordoned.
- DaemonSet pods are not evicted, because their controller would recreate them on the same node.

**Drain is not the same as losing a node**

A drain is graceful and respects PDBs. To test a node disappearing suddenly, use [Node restart](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-restart.md), or simulate a partition with [Node network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-network-loss.md). Those faults exercise different eviction paths.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to check each layer automatically:
- **Application availability:** Watch the error rate and request success of the workloads being evicted. What matters is whether traffic kept flowing during the drain. Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) to check endpoint health throughout the experiment.
- **Cluster state:** Check that each workload's `availableReplicas` never drops below its PDB minimum. Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that runs `kubectl get pdb` to assert it.
- **Eviction and scheduling metrics:** Track `kube_pod_status_reason{reason="Evicted"}`, `kube_poddisruptionbudget_status_current_healthy`, and pod scheduling latency. Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes/prometheus-apm-probes.md) to fail the experiment on a PDB violation or when rescheduling takes too long.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment runs, confirm that the drain is progressing:
1. Confirm the node is cordoned.
The output is `true` while the fault runs and `false` after it ends.
2. Watch pods leave the node.
Pods move to `Terminating` and then disappear. DaemonSet pods stay on the node.
3. Look for evictions and PDB rejections.
The API server reports `Cannot evict pod as it would violate the pod's disruption budget` when a PDB blocks an eviction.
4. Confirm workload availability stayed above the PDB minimum.
`currentHealthy` stays greater than or equal to `desiredHealthy` throughout the drain.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The node returns to service on its own once the fault ends. Observe the following cases:
- **End of duration:** When `TOTAL_CHAOS_DURATION` elapses, the chaos infrastructure uncordons the node and new pods can be scheduled on it again. Evicted pods are not moved back; they stay on the nodes the scheduler placed them on.
- **Pods stuck in**`Pending`**:** If the other nodes lack capacity, evicted pods stay `Pending` until a cluster autoscaler adds capacity or you uncordon the node with `kubectl uncordon <target-node>`.
- **StatefulSet pods stuck in**`Terminating`**:** A StatefulSet pod can stay `Terminating` while its PVC detaches. Force-delete it to release the slot:
- **Chaos infrastructure crashes mid-experiment:** The node can stay cordoned after `TOTAL_CHAOS_DURATION`. Uncordon it manually:
- **Abort the experiment early:** Stopping the experiment in Chaos Studio uncordons the node and stops further evictions.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Serverless Kubernetes \(EKS Fargate, ACI virtual nodes, GKE Autopilot\):** The environments do not expose nodes you can cordon, or apply their own scheduling controls that override a drain.
- **Workloads without a PDB that you cannot afford to lose:** Every replica on the node can be evicted at once. Configure a PDB before you run the fault.
- **Pods pinned to the target node:** Pods with `hostPath` volumes, local persistent volumes, or strict node affinity cannot reschedule, and stay `Pending` for the whole fault.
- **Single-node clusters:** There is no other node to reschedule to, so every workload is `Pending` for the whole fault.
- **Chaos infrastructure on the target node:** If the chaos infrastructure pods run on the drained node, the fault may fail to uncordon it. Schedule the chaos infrastructure outside the blast radius.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Node drain completes but no pods were evicted from the node

The node most likely runs only DaemonSet pods, which a drain does not evict. Run `kubectl get pods -A --field-selector spec.nodeName=<target-node> -o wide` and check each pod's owner. If every pod belongs to a DaemonSet, the fault behaved correctly; choose a node that runs workload pods.

Node drain makes no progress because a PodDisruptionBudget blocks eviction

A PDB requires more healthy replicas than the workload currently has, so the API server refuses every eviction. Run `kubectl get pdb -A -o wide` and check the `ALLOWED DISRUPTIONS` column. If it is `0`, scale the workload up so the PDB allows one disruption, or relax `minAvailable` for the experiment.

Node stays cordoned after Node drain completes

The chaos infrastructure could not send the uncordon request, usually because its own pods were evicted or crashed. Run `kubectl uncordon <target-node>`, then confirm scheduling has resumed with `kubectl describe node <target-node>`. For later runs, schedule the chaos infrastructure on a node outside the blast radius.

Pods stay Pending after Node drain because no other node has capacity

The cluster does not have enough capacity on its other Ready nodes for the drained pods. If you run a cluster autoscaler, check its logs for scale-up attempts; if not, the experiment has found a capacity gap. Uncordon the original node so pods can return, or add capacity.

StatefulSet pods stay Terminating after Node drain evicts them

The pod is waiting for its PVC to detach or for a finalizer to complete. Run `kubectl delete pod <pod-name> -n <namespace> --force --grace-period=0`, then confirm the PVC is released and the new pod attaches it. If this happens repeatedly, check the storage driver's logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Pod delete](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-delete.md): Deletes individual pods to test workload resilience without involving the node.
- [Node restart](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-restart.md): Tests the same rescheduling with no graceful eviction; the node goes away and comes back, like a hard reboot.
- [Node taint](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-taint.md): Adds a taint to the node, optionally with the `NoExecute` effect that evicts pods without a matching toleration. Use it to test scheduling policy without a full drain.

| [Previous Node CPU Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-cpu-hog.md) | [Next Node I/O Stress](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-io-stress.md) |

Last updated 13 days ago

Was this helpful?
```bash
kubectl get node <target-node> -o jsonpath='{.spec.unschedulable}'
```
```bash
kubectl get pods -A --field-selector spec.nodeName=<target-node> -o wide -w
```
```bash
kubectl get events -A --field-selector reason=Evicted -w
kubectl get events -A | grep -i 'disruption'
```
```bash
kubectl get pdb <name> -n <namespace> -o jsonpath='{.status.currentHealthy} {.status.desiredHealthy}'
```
```bash
kubectl delete pod <pod-name> -n <namespace> --force --grace-period=0
```
```
kubectl uncordon <target-node>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Node drain cordons a target node and evicts its pods through the Kubernetes Eviction API, respecting any PodDisruptionBudget \(PDB\) you have configured. The node is marked unschedulable so no new pods land on it, and it is uncordoned at the end of the fault.

Use Node drain to simulate planned work on a node, such as:
- A rolling Kubernetes upgrade
- A hardware refresh
- OS patching
- A cluster autoscaler scale-down
- An operator taking a node out of rotation for maintenance

Property

Value

**Fault ID**

`node-drain`

**Target**

A Kubernetes node and the pods scheduled on it

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except GKE Autopilot

**Reversible**

Yes. The node is uncordoned at the end of the fault; evicted pods stay on the nodes they were rescheduled to.