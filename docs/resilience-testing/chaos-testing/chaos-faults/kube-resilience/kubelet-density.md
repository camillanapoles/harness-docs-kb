---
title: "kubelet-density"
path: /resilience-testing/chaos-testing/chaos-faults/kube-resilience/kubelet-density.md
depth: 4
in_degree: 1
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Kubelet resilience:** When `POD_COUNT` pods land on `TARGET_NODE` at once, does the kubelet stay responsive \(heartbeats, status updates\) inside its SLA?
- **Pod-create throughput:** Does the API server / scheduler / kubelet handle the burst inside the target latency, or do scheduling backlogs and `ContainerCreating` queues build up?
- **HPA fidelity:** Does horizontal pod autoscaling react inside the alerting SLA when load suddenly grows on the targeted node?
- **Topology constraints:** Do node selectors, tolerations, affinity/anti-affinity, topology spread constraints, and zone distribution stay enforced during a pod-storm?
- **Workload impact:** Do co-located workloads on the same node degrade \(CPU, memory, network\) when the storm hits, and do their alerts fire correctly?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later is installed in the target cluster. Go to [Get started](../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Target node reachable:** `TARGET_NODE` exists in the cluster and is in `Ready` state. If `TARGET_NODE` is empty, the fault selects a random ready node.
- **Headroom on the target node:** The node has enough allocatable CPU, memory, pod count \(kubelet `--max-pods`\), and image-pull bandwidth to host `POD_COUNT` extra pods.
- **Image accessible:** `POD_IMAGE` is pullable from the cluster \(or the default `gcr.io/google_containers/pause-amd64:3.0` is reachable\).

### PermissionsDirect link to heading(permissions)

The fault needs no container privileges. The fault runs on a cluster-scoped install with the , and also reads `nodes` \(`""`\) with `get` and `list` to choose the target node, which the cluster-scoped manifest already includes. When `TARGET_NAMESPACE` is not the chaos runner namespace, the core `pods` rules must also apply in `TARGET_NAMESPACE`.

Go to [Kubernetes fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) for the core rules and the container privileges each fault needs.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Kubelet density to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`TOTAL_CHAOS_DURATION`

Total duration of the fault, in seconds. The pods stay running on the target node for this period.

`60`

`POD_COUNT`

Number of pods to create on the target node during the chaos window.

`50`

**Targeting**

`TARGET_NODE`

Name of the target node where the storm pods are created. Leave empty to choose a random ready node.

`""`

`TARGET_NAMESPACE`

Namespace where the storm pods are created. Empty defaults to the chaos runner namespace.

`""`

**Advanced**

`POD_IMAGE`

Container image for each storm pod. The default is a small `pause` image so the storm exercises kubelet, not the runtime.

`gcr.io/google_containers/pause-amd64:3.0`

`POD_SELECTOR`

Label selector applied to the storm pods \(also used to clean them up at the end\).

`{name: kubelet-density-app}`

`POD_TEMPLATE_CM`

Name of a ConfigMap that contains a custom pod template \(`spec` only\). Empty uses the default template.

`""`

`POD_TEMPLATE_PATH`

Path inside the ConfigMap mount where the pod template YAML is read from.

`/templates/pod.yml`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault schedules `POD_COUNT` pods \(each using `POD_IMAGE` or the template from `POD_TEMPLATE_CM`\) onto `TARGET_NODE`, waits for `TOTAL_CHAOS_DURATION`, then deletes every pod matching `POD_SELECTOR` from `TARGET_NAMESPACE`.
- The target node sees a sudden burst of `Pending` → `ContainerCreating` → `Running` transitions for `POD_COUNT` extra pods.
- Kubelet metrics \(`kubelet_runtime_operations_duration_seconds`, `kubelet_pod_start_duration_seconds`\) shift upward.
- Node allocatable resources shrink; co-located workloads may degrade on CPU, memory, network, or PIDs.
- The HPA on the workload \(if configured\) may scale up in response to the load.
- After the duration ends, the storm pods are deleted; node resources return to baseline as the runtime tears them down.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Kubelet health:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `kubelet_pod_start_duration_seconds` and assert the p95 stays inside the SLA.
- **Pod scheduling:** Use a Prometheus probe on `scheduler_pending_pods` and assert the queue drains within the expected window.
- **Workload availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint served by pods that share the target node.
- **Autoscaling:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `kubectl get hpa <name> -o jsonpath='{.status.currentReplicas}'` and assert the HPA reacted.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the storm pods were created and then cleaned up:
1. List the storm pods on the target node.
The output should list `POD_COUNT` pods, all scheduled on `TARGET_NODE`, during the chaos window.
2. Inspect the node's pod density.
Allocated CPU / memory / pod count should rise during the chaos window and fall back afterwards.
3. Inspect kubelet log on the node \(if you have SSH\).
Look for pod-create activity during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod deletes every pod matching `POD_SELECTOR` in `TARGET_NAMESPACE` when `TOTAL_CHAOS_DURATION` elapses.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also triggers the cleanup delete.
- **Manual recovery:** If the storm pods survive an abort, delete them with `kubectl delete pods -n <TARGET_NAMESPACE> -l name=kubelet-density-app`.
- **Workload recovery:** Co-located workloads recover as soon as the storm pods are removed; the HPA may scale back in over its own cooldown.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Single node per run:** Each fault run targets one node \(`TARGET_NODE`\). Use multiple experiments to stress more than one node.
- **Kubelet**`max-pods`**:** If `POD_COUNT` plus the node's existing pods exceeds the kubelet `--max-pods` \(default `110`\), the extras stay `Pending`.
- **Image pull contention:** If `POD_IMAGE` is large or not cached, image-pull bandwidth dominates the storm; use the default `pause` image to focus on kubelet behaviour.
- **Cluster autoscaler:** When enabled, the cluster autoscaler may not react because the fault targets one specific node, not unschedulable pods.
- **No mid-flight resize:** `POD_COUNT` cannot be adjusted during the chaos window; abort and re-run to change it.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Kubelet density storm pods stay Pending

The target node may not have allocatable headroom for `POD_COUNT` extra pods. Check `kubectl describe node <TARGET_NODE>` for `Allocatable` vs `Allocated`. Either reduce `POD_COUNT` or choose a less-loaded node.

ImagePullBackOff on storm pods

`POD_IMAGE` must be reachable from every node in the cluster. The default `gcr.io/google_containers/pause-amd64:3.0` is small and widely cached. If your nodes cannot reach `gcr.io`, mirror the image to your own registry and pass it via `POD_IMAGE`.

Storm pods landed on a different node

Confirm `TARGET_NODE` matches `kubectl get nodes` exactly. If `TARGET_NODE` is empty, the fault picks a random ready node. Check taints on the target node with `kubectl describe node <TARGET_NODE>`. The default template does not tolerate taints.

Storm pods remained after the experiment ended

If the cleanup delete failed \(for example because the chaos pod aborted ungracefully\), run `kubectl delete pods -n <TARGET_NAMESPACE> -l name=kubelet-density-app` to remove them manually.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Node CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-cpu-hog.md): Stress CPU on a node instead of overloading the kubelet with pod creates.
- [Node memory hog](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-memory-hog.md): Stress memory on a node instead of pod density.
- [Pod delete](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-delete.md): Delete existing pods instead of creating a burst.

| [Previous Kube Resilience](../../../../resilience-testing/chaos-testing/chaos-faults/kube-resilience.md) | [Next Custom Faults](../../../../resilience-testing/chaos-testing/chaos-faults/custom-faults.md) |

Last updated 12 days ago

Was this helpful?
```bash
kubectl get pods -n <TARGET_NAMESPACE> -l name=kubelet-density-app -o wide
```
```bash
kubectl describe node <TARGET_NODE> | grep -E "Non-terminated Pods|Allocatable|Allocated"
```
```bash
sudo journalctl -u kubelet -n 200 --no-pager | grep -E "PodWorkers|SyncLoop|image"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Kubelet density creates `POD_COUNT` pods on the target Kubernetes node \(`TARGET_NODE`\) for `TOTAL_CHAOS_DURATION`, then deletes them. The pods are scheduled with a node selector or affinity that pins them to the target node, so the kubelet on that node has to handle a sudden burst of pod-create requests in a short window.

Use Kubelet density to test how a node, the kubelet, the container runtime, and any co-located workloads behave under a pod-storm: whether the kubelet stays responsive, whether image pulls and CNI setup keep up, whether the HPA reacts correctly, and whether monitoring detects the saturation within the alerting SLA.

Property

Value

**Fault ID**

`kubelet-density`

**Target**

Kubernetes nodes

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All

**Reversible**

Yes. The fault deletes the pods it created when it ends.