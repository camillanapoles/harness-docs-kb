---
title: "node-cpu-hog"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-cpu-hog.md
depth: 5
in_degree: 8
out_degree: 13
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **CPU isolation between pods:** Do `Guaranteed` and `Burstable` pods with CPU requests stay protected when a `BestEffort` workload monopolises the node, or does the CFS fail to enforce isolation?
- **Horizontal Pod Autoscaler reaction:** Does the HPA scale the workload out fast enough when CPU on its target pods spikes, or does the lag cause SLO breaches?
- **Vertical scaling and VPA:** When a single pod's CPU usage climbs because the node is busy, does VPA bump the request, and does the scheduler find a healthier node?
- **Cluster autoscaler reaction:** When scheduling stalls because available CPU is exhausted, does the cluster autoscaler add a node within the expected window?
- **Application performance under CPU starvation:** Do request handlers, garbage collectors, and background workers degrade gracefully, or does throughput collapse non-linearly?
- **Kubelet stability under pressure:** Does the kubelet keep renewing the node lease and serving readiness checks when the node is saturated, or does the node flip to `NotReady` because critical control loops missed their cadence?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later is installed in the target cluster. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Privileged pods allowed:** The cluster lets you schedule privileged pods in the chaos namespace. The fault runs CPU pressure against the host's resources.
- **Container runtime access:** The chaos infrastructure can reach the container runtime on the target nodes. The default `containerd` socket path is mounted automatically.
- **Node readiness:** Target nodes are in `Ready` state before the fault is launched. The fault reports a precheck failure otherwise.
- **Workload protections in place:** The workloads under test have CPU requests and \(ideally\) limits configured. Without requests, the scheduler cannot reason about CPU pressure and the experiment observes generic slowness rather than meaningful eviction or throttling signals.
- **Chaos infrastructure isolation:** The target nodes are not single points of failure for the chaos infrastructure itself. If chaos control-plane pods are scheduled on the saturated node, the experiment loses observability and may fail to roll back.

### PermissionsDirect link to heading(permissions)

The fault runs a privileged helper pod as root, so the cluster must allow privileged pods in the chaos runner namespace. The fault runs on a cluster-scoped install with only the .

Go to [Kubernetes fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) for the core rules and the container privileges each fault needs.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Node CPU hog to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`NODE_CPU_CORE`

Number of CPU cores to fully consume on the target node. Set to `0` to use `CPU_LOAD` instead.

`1`

`CPU_LOAD`

Percentage of total node CPU to consume. Honored only when `NODE_CPU_CORE` is `0`.

`100`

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

`0`

`SEQUENCE`

When multiple nodes are targeted, inject `parallel` \(all at once\) or `serial` \(one after another\).

`parallel`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

**Choose cores or load, not both**

`NODE_CPU_CORE` and `CPU_LOAD` are mutually exclusive. If both are non-zero, `NODE_CPU_CORE` wins. To use `CPU_LOAD`, set `NODE_CPU_CORE: '0'` explicitly.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault drives sustained CPU load on the target node for the configured duration, consuming a specified number of cores or a percentage of total CPU, so workloads sharing the node experience throttling, contention, and elevated tail latency.

The blast radius spans several layers of the node:

Layer

What happens under CPU pressure

Kernel CFS scheduler

`Guaranteed` pods \(CPU requests = limits\) keep their slice. `Burstable` pods get proportional shares above their request. `BestEffort` pods are starved first.

Kubelet

Heartbeats, lease renewals, and probe execution slow. At sustained 100% saturation, kubelet itself can miss its `node-monitor-grace-period`.

Application pods

Latency rises, queue depth grows, and SLOs degrade. CPU throttling shows up in cgroup metrics \(`container_cpu_cfs_throttled_seconds_total`\).

Autoscalers

HPA reacts on CPU metrics; cluster autoscaler reacts on unschedulable pods. Both have minute-scale reaction times.
- CPU usage on the target node rises to the cores listed in `NODE_CPU_CORE`. If you set `NODE_CPU_CORE` higher than the node has, the fault still saturates whatever is available.
- Pods with CPU requests keep their guaranteed slice via the CFS scheduler. Pods without requests \(`BestEffort`\) are the first to degrade.
- Application latency rises before throughput drops. Watch p99 latency, not just average CPU usage.
- If `TOTAL_CHAOS_DURATION` is short \(under 30 seconds\), most clusters absorb the spike without any pod eviction or `NotReady` transition. Longer durations at 100% load can trigger eviction policies tuned in the kubelet.
- HPA and cluster autoscaler reactions have a built-in delay \(default scrape interval plus the reaction window, usually 1 to 5 minutes\). Experiments shorter than the reaction window are not testing autoscaling. They are testing burst absorption.

**Hog and reschedule are different signals**

The fault tests how the cluster handles a CPU-saturated node that is still reachable. To test eviction and rescheduling specifically, use [Node drain](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-drain.md) or [Node restart](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-restart.md). To test pod-level isolation, use [Pod CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-cpu-hog.md).

### Signals to watchDirect link to heading(signals-to-watch)

A useful experiment captures signals from three layers. Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer automatically:
- **Cluster state:** Run `kubectl top node <name>` to see CPU saturation in real time and `kubectl get pods --field-selector spec.nodeName=<name> -o wide -w` to track any eviction. Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) to validate that no critical pods leave `Running` state.
- **Application service-level indicators:** Watch error rate, p99 latency, and queue depth for workloads on the affected node. The signal that matters is whether the affected pods degrade gracefully or amplify the failure. Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) for direct endpoint latency.
- **Autoscaler and throttling metrics:** Track `container_cpu_cfs_throttled_seconds_total`, HPA replica counts, and cluster autoscaler scale-up events. Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) or an [APM probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) to fail the experiment when throttling exceeds your safe ceiling or autoscaling does not kick in within its expected window.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm that CPU pressure is reaching the node:
1. Check CPU usage on the node.
Total CPU usage should jump close to the number of cores you allocated \(or the percentage if you used `CPU_LOAD`\). If it stays flat, the fault is not driving load on the expected node.
2. Look for throttling in the affected workloads.
`nr_throttled` should be non-zero and increasing for pods with CPU limits on the affected node.
3. **Watch application latency.** Open your dashboard for any service with pods on the affected node and confirm p99 has stepped up. If you do not see the step, either the pod has plenty of headroom in its CPU request, or it is scheduled on a different node.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** When `TOTAL_CHAOS_DURATION` elapses, the CPU load is removed automatically and node CPU usage returns to baseline within seconds. There is no state to clean up.
- **No pod eviction in the common case:** Short experiments at default settings do not normally evict pods. If your `TOTAL_CHAOS_DURATION` is long \(several minutes at 100%\) and your kubelet has CPU-pressure-based eviction enabled, pods may have been evicted. Verify with `kubectl get events --field-selector reason=Evicted`.
- **Autoscaled replicas stay scaled:** If HPA scaled the workload up during the fault, the extra replicas remain until HPA's scale-down policy reclaims them \(default 5 minutes of stabilization\).
- **If automated cleanup did not complete:** CPU pressure stops as soon as the chaos pod exits. No node-level cleanup is required.
- **Abort the experiment early:** Stop the experiment from Harness Chaos Studio. CPU usage returns to baseline once the chaos pod exits.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Serverless Kubernetes \(EKS Fargate, ACI virtual nodes, GKE Autopilot\):** The platforms do not expose real nodes or allow the privileged access the fault needs.
- **Windows nodes:** The fault is supported on Linux nodes only. Use a Windows-equivalent CPU stress fault on Windows-only workloads.
- **Single-node clusters or co-located chaos infrastructure:** If the chaos infrastructure pods live on the node you are about to saturate, the experiment loses observability and the chaos infrastructure may itself be throttled out. Schedule chaos infrastructure on a node outside the blast radius.
- **Workloads without CPU requests or limits:** Without resource requests, the scheduler treats every pod as `BestEffort` and the experiment observes only generic slowness, with no meaningful isolation or eviction signal.
- **Very short durations:** Experiments shorter than the HPA reaction window \(typically 1 to 5 minutes\) test burst absorption, not autoscaling. Use a `TOTAL_CHAOS_DURATION` of at least one full HPA reaction cycle to test scale-out behavior.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Node CPU hog experiment stays Pending or never starts

Inspect the chaos pods with `kubectl describe pod <chaos-pod> -n <chaos-namespace>`. The most common causes are taints on the target node that the chaos pods do not tolerate, insufficient CPU available to schedule the chaos pod, or a Pod Security admission policy blocking privileged pods. Add the required tolerations, free resources on the node, or run in a namespace with the `privileged` Pod Security level.

Node CPU hog runs but kubectl top shows CPU usage unchanged on the target node

The chaos pod may be constrained by its own CPU limit, or it may be scheduled on a different node than expected. Verify with `kubectl get pods -n <chaos-namespace> -o wide` that the chaos pod is on the intended target node, and remove or raise its CPU limit if it is constrained.

Node flips to NotReady during Node CPU hog and does not recover after the experiment ends

At sustained 100% CPU, kubelet may miss lease renewals long enough for the controller-manager to taint the node. When CPU returns to baseline, the node usually recovers automatically within a minute or two. If it does not, check kubelet logs on the node \(`journalctl -u kubelet`\) for crashes or panics, and verify with `kubectl describe node <node>` that no `NoExecute` taint remains.

HorizontalPodAutoscaler does not scale up during Node CPU hog even though CPU usage is high

HPA reacts on the metric you configured, usually average CPU utilization across the deployment. If only one pod \(on the affected node\) is hot and the others are idle, the average may stay below the scale-up threshold. Configure the HPA against a per-pod metric or use a longer chaos duration so the cluster autoscaler has time to spread the workload. Verify with `kubectl describe hpa <hpa-name>` what the current metric value is during the fault.

Pods on the target node get evicted during Node CPU hog and stay Pending after recovery

If the kubelet has CPU-pressure eviction enabled and the chaos duration crosses the eviction threshold, `BestEffort` pods are evicted first. After the fault, the scheduler tries to reschedule them. If they stay Pending, check `kubectl describe pod <target-pod> -n <namespace>` for scheduler hints; common causes are insufficient capacity on other nodes or taints/affinities that pin them to the affected node.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Node memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-memory-hog.md): Same blast-radius shape but applies memory pressure instead of CPU. Use it to test eviction by `memory.available` instead of throttling.
- [Node I/O stress](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-io-stress.md): Stresses disk I/O on the node rather than CPU. Use it to test disk-bound workloads.
- [Pod CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-cpu-hog.md): Scope CPU pressure to a single pod rather than the whole node. Use it to test pod-level CPU limits and throttling.

| [Previous Kubelet Service Kill](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/kubelet-service-kill.md) | [Next Node Drain](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-drain.md) |

Last updated 13 days ago

Was this helpful?
```
kubectl top node <target-node>
```
```bash
kubectl exec -n <namespace> <pod-name> -- \

 cat /sys/fs/cgroup/cpu.stat 2>/dev/null | grep -E 'nr_throttled|throttled_usec'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Node CPU hog drives sustained CPU pressure on a target node for a configurable duration. Every workload that shares the node competes for the remaining cycles: application pods, DaemonSets, kube-proxy, and the kubelet itself.

Use Node CPU hog to simulate a CPU-starved neighbor: a runaway batch job, a misconfigured workload that ignores its CPU limit, an autoscaler that has not caught up with traffic, or a node that has lost a CPU socket to a hardware fault.

Property

Value

**Fault ID**

`node-cpu-hog`

**Target**

Kubernetes nodes

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except GKE Autopilot

**Reversible**

Yes. The fault stops the CPU load when it ends.