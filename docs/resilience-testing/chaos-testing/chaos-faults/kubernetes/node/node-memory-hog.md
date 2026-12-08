---
title: "node-memory-hog"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-memory-hog.md
depth: 5
in_degree: 5
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **QoS-based eviction order:** When the kubelet starts evicting, do `Guaranteed` workloads stay protected while `BestEffort` and over-quota `Burstable` pods are reclaimed first?
- **Pod priority and preemption:** Does pod priority correctly influence which workloads survive an eviction sweep?
- **HPA and VPA reactions:** When the memory footprint of a service grows because the node is under pressure, do autoscaling controllers add capacity in time?
- **OOM kill behavior at the container level:** Does the application restart cleanly after an OOM kill, or does it leave behind leaked state \(open file handles, half-written files, orphaned children\)?
- **Restart-loop and crash-loop containment:** Does a single OOM kill stay contained, or does it cascade into a `CrashLoopBackOff` because the new pod immediately hits the same constraint?
- **Memory-leak detection in monitoring:** Do your alerts fire on the right signal \(working set growth, eviction rate, OOM count\), and at the right severity?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later is installed in the target cluster. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Privileged pods allowed:** The cluster lets you schedule privileged pods in the chaos namespace. The fault allocates memory against the host.
- **Container runtime access:** The chaos infrastructure can reach the container runtime on the target nodes. The default `containerd` socket path is mounted automatically.
- **Node readiness:** Target nodes are in `Ready` state before the fault is launched. The fault reports a precheck failure otherwise.
- **Workloads have memory requests and limits:** Without memory requests, the kubelet cannot reason about QoS class, every pod is treated as `BestEffort`, and the experiment observes generic eviction noise rather than meaningful prioritization.
- **Chaos infrastructure isolation:** The target nodes are not single points of failure for the chaos infrastructure itself. If chaos control-plane pods are scheduled on the saturated node and end up evicted, the experiment loses observability.

### PermissionsDirect link to heading(permissions)

The fault runs a privileged helper pod as root, so the cluster must allow privileged pods in the chaos runner namespace. The fault runs on a cluster-scoped install with only the .

Go to [Kubernetes fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) for the core rules and the container privileges each fault needs.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Node memory hog to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`MEMORY_CONSUMPTION_PERCENTAGE`

Memory to consume as a percentage of the node's total capacity. When non-zero, it takes precedence over `MEMORY_CONSUMPTION_MEBIBYTES`.

`0`

`MEMORY_CONSUMPTION_MEBIBYTES`

Memory to consume as an absolute value in MiB. Used when `MEMORY_CONSUMPTION_PERCENTAGE` is `0` \(the default\).

`500`

`NUMBER_OF_WORKERS`

Number of VM workers used to allocate memory. More workers reach the target faster but use more CPU.

`1`

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`30`

**Targeting**

`TARGET_NODES`

Comma-separated list of node names to target. Go to to read more.

`""`

`NODE_LABEL`

Label selector for choosing target nodes. Go to to read more.

`""`

`NODES_AFFECTED_PERCENTAGE`

Percentage of nodes \(matching the selector\) to target. `0` means one node.

`SEQUENCE`

When multiple nodes are targeted, inject `parallel` \(all at once\) or `serial` \(one after another\).

`parallel`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

**Choose percentage or absolute bytes, not both**

`MEMORY_CONSUMPTION_PERCENTAGE` and `MEMORY_CONSUMPTION_MEBIBYTES` are mutually exclusive. The default configuration consumes `500` MiB \(the `MEMORY_CONSUMPTION_PERCENTAGE` default of `0` cedes precedence to the absolute value\). To consume a percentage of node memory instead, set `MEMORY_CONSUMPTION_PERCENTAGE` to a non-zero value; start at 30% to 50% on production-shaped nodes because higher values cross kubelet eviction thresholds quickly.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault allocates a specified percentage of the target node's memory for the configured duration, so workloads sharing the node experience kubelet eviction or container OOM kills once the kubelet's memory-pressure threshold is crossed.

The kubelet eviction manager ranks pods for eviction in this order:

Eviction order

What is reclaimed

`BestEffort` pods \(no memory request\)

Reclaimed first. Cheapest cost to the cluster.

`Burstable` pods using more than their memory request

Reclaimed next, ranked by how far over request they are.

`Guaranteed` pods \(memory request = limit\)

Reclaimed last, only when the kernel itself is about to OOM.

OOM killer

Fires inside individual containers that exceed their per-container memory limit.

The kubelet emits `Evicted` events naming the evicted pod and the eviction signal. Watch for them with `kubectl get events --field-selector reason=Evicted`.
- Memory consumed by the fault is added on top of whatever the node was already using. A 30% setting on a node already at 60% utilization pushes the node to 90% and likely trips kubelet eviction thresholds.
- The kubelet evicts whole pods, not individual containers. Once a pod is evicted, the scheduler tries to place it on another node with capacity.
- Application containers that hit their own memory limit are OOM-killed by the kernel and counted in `kube_pod_container_status_restarts_total`. This is independent of node eviction.
- If `NUMBER_OF_WORKERS` is high, memory is allocated faster but consumes more CPU. For most experiments, the default `1` is enough; raise it only if you want to reach the target memory consumption in the first few seconds.
- The node almost never flips to `NotReady` from memory pressure alone. Eviction is the expected outcome, not partition.

**Hog and OOM are different signals**

The fault tests how the cluster handles a memory-saturated node. To test how a single pod handles hitting its container memory limit specifically, use [Pod memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-memory-hog.md). The mechanisms and observed signals are different.

### Signals to watchDirect link to heading(signals-to-watch)

A useful experiment captures signals from three layers. Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer automatically:
- **Cluster state and eviction:** Run `kubectl top node <name>` and `kubectl get events --field-selector reason=Evicted -n <namespace> -w` to see eviction in real time. Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) to validate that critical pods stay scheduled and `Running`.
- **Application service-level indicators:** Watch error rate and request availability for the affected workloads. The signal that matters is whether QoS protected the right pods. Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) for direct endpoint health.
- **Eviction and OOM metrics:** Track `kube_pod_status_reason{reason="Evicted"}`, `node_memory_MemAvailable_bytes`, and `kube_pod_container_status_restarts_total` for OOM-driven restarts. Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) or an [APM probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) to fail the experiment when an unexpected pod is evicted or when restart counts spike.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm that memory pressure is reaching the node:
1. Check memory usage on the node.
Memory usage should rise toward the percentage you configured. If it stays flat, the fault is not driving memory pressure on the expected node.
2. Watch for eviction events.
At higher consumption levels you should see `Evicted` events listing `MemoryPressure` as the reason. If no evictions occur, either the node had plenty of free memory or `MEMORY_CONSUMPTION_PERCENTAGE` was set too low to cross the kubelet's eviction threshold.
3. Look for OOM kills in pods that breached their own limit.
`Reason: OOMKilled` and `Exit Code: 137` indicate a container-level OOM, separate from kubelet eviction.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** When `TOTAL_CHAOS_DURATION` elapses, the allocation is freed and node memory returns to baseline within a few seconds.
- **Evicted pods reschedule:** Pods that were evicted during the fault are scheduled on other Ready nodes by the scheduler. They are not placed back on the recovered node automatically.
- **Pods stuck**`Pending`**:** If your cluster lacks capacity on other nodes, evicted pods may sit in `Pending`. The cluster autoscaler should add capacity if configured. Otherwise, the pods land back on the recovered node only after another scheduling cycle.
- **Container OOM restarts:** Containers that were OOM-killed during the fault are restarted by the kubelet. If a container hits its limit again immediately on restart, it can enter `CrashLoopBackOff`. Investigate and raise the per-container memory limit before re-running.
- **If automated cleanup did not complete:** Memory is reclaimed as soon as the chaos pod exits. No node-level cleanup is required.
- **Abort the experiment early:** Stop the experiment from Harness Chaos Studio. Memory is reclaimed once the chaos pod exits.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Serverless Kubernetes \(EKS Fargate, ACI virtual nodes, GKE Autopilot\):** The platforms do not expose real nodes or allow the privileged access the fault needs.
- **Windows nodes:** The fault is supported on Linux nodes only.
- **Single-node clusters or co-located chaos infrastructure:** If the chaos infrastructure pods live on the node you are about to saturate, the kubelet may evict them along with everything else, and the experiment loses observability. Schedule chaos infrastructure on a node outside the blast radius.
- **Workloads without memory requests:** Without requests, every pod is `BestEffort` and the experiment observes generic eviction rather than meaningful QoS prioritization.
- **Very large consumption values on small nodes:** Setting `MEMORY_CONSUMPTION_PERCENTAGE` close to 100% on a node with less headroom than the chaos pod needs can OOM the chaos pod itself before it produces useful signal. Start at 30% to 50% and tune from there.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Node memory hog experiment stays Pending or never starts

Inspect the chaos pods with `kubectl describe pod <chaos-pod> -n <chaos-namespace>`. The most common causes are taints on the target node that the chaos pods do not tolerate, insufficient memory available to schedule the chaos pod, or a Pod Security admission policy blocking privileged pods. Add the required tolerations, free resources on the node, or run in a namespace with the `privileged` Pod Security level.

Node memory hog runs but kubectl top shows memory usage unchanged on the target node

The chaos pod may be constrained by its own memory limit, or it may be scheduled on a different node than expected. Verify with `kubectl get pods -n <chaos-namespace> -o wide` that the chaos pod is on the intended target node, and remove or raise its memory limit if it is constrained.

No pods are evicted during Node memory hog even at high MEMORY\_CONSUMPTION\_PERCENTAGE

The kubelet's eviction thresholds \(`memory.available`, `nodefs.available`\) may not be set, or the node simply has enough free memory left after the hog. Check kubelet config on the node with `kubectl get --raw /api/v1/nodes/<node>/proxy/configz | jq .evictionHard`. Raise the consumption value or lower the eviction threshold \(in a non-production cluster\) to reproduce eviction reliably.

Helper pod is killed with OOMKilled during Node memory hog instead of evicting other pods

The chaos pod hit its own container memory limit before the kubelet reached its node-level eviction threshold. Lower `MEMORY_CONSUMPTION_MEBIBYTES` so the chaos pod stays within bounds, or raise the chaos pod's memory limit. Inspect the chaos pod with `kubectl describe pod <chaos-pod> -n <chaos-namespace>` to confirm the last state shows `OOMKilled` and `Exit Code: 137`.

Critical Guaranteed pods are evicted during Node memory hog

`Guaranteed` pods should be the last to be evicted. If they are reclaimed first, verify their QoS class with `kubectl describe pod <target-pod> -n <namespace> | grep QoS`. The most common cause is that their memory request and limit are not exactly equal, downgrading them to `Burstable`. Set request equal to limit for both memory and CPU on critical pods.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Node CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-cpu-hog.md): Same blast-radius shape but applies CPU pressure instead of memory. Use it to test throttling rather than eviction.
- [Node I/O stress](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-io-stress.md): Stresses disk I/O on the node. Use it to test disk-bound workloads.
- [Pod memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-memory-hog.md): Scope memory pressure to a single pod rather than the whole node. Use it to test per-container OOM behavior.

| [Previous Node I/O Stress](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-io-stress.md) | [Next Node Network Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-network-latency.md) |

Last updated 13 days ago

Was this helpful?
```
kubectl top node <target-node>
```
```bash
kubectl get events --field-selector reason=Evicted --all-namespaces -w
```
```bash
kubectl get pods --field-selector spec.nodeName=<target-node> -o wide
kubectl describe pod <restarted-pod> | grep -A3 'Last State'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Node memory hog consumes a configurable share of a target node's memory for a configurable duration. As free memory drops, the kubelet's eviction thresholds trip and pods are evicted in QoS order: `BestEffort` first, then `Burstable` \(the pods that exceed their request the most\), then `Guaranteed` only as a last resort.

Use Node memory hog to simulate a memory-leak neighbor: a runaway batch process, a JVM heap that grew past its node-level budget, or a container that ignores its memory limit and consumes whatever the kernel gives it.

Property

Value

**Fault ID**

`node-memory-hog`

**Target**

Kubernetes nodes

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except GKE Autopilot

**Reversible**

Yes. The fault frees the memory it allocated when it ends.