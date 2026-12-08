---
title: "kubelet-service-kill"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/node/kubelet-service-kill.md
depth: 5
in_degree: 4
out_degree: 13
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Stateful workload recovery from kubelet-only outage:** Do databases, message brokers, and StatefulSet replicas \(PostgreSQL, Kafka, Cassandra, etcd\) survive the eviction cascade and recover within your SLO?
- **Difference between kubelet outage and full node loss:** Does your alerting distinguish a kubelet outage \(where the underlying VM and applications keep running but become unobservable\) from a real node loss?
- **Eviction window tuning:** Are `tolerationSeconds` on critical workloads tuned correctly, so that short kubelet hiccups do not unnecessarily evict pods?
- **DaemonSet and CNI agent behavior:** When the kubelet returns, do DaemonSets, CNI agents, and other critical infrastructure pods come back cleanly?
- **PVC and storage reattachment:** Do PVs detach from the `NotReady` node and reattach to the rescheduling node, especially for cloud block storage backed by attach/detach controllers?
- **Faster-recovery alternative to node-restart:** Use the fault when you want the `NotReady` signal without paying the full cost of a reboot, for example to test eviction repeatedly in an experiment loop.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later is installed in the target cluster. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Kubelet runs as a systemd service:** The fault stops the kubelet through systemd. On nodes that run the kubelet differently \(containerized, static manifest only, supervisord-managed\), the fault does not work.
- **Privileged pods allowed:** The cluster lets you schedule privileged pods with `hostPID` and the required capabilities in the chaos namespace.
- **Container runtime access:** The chaos infrastructure can reach the container runtime on the target nodes.
- **Node readiness:** Target nodes are in `Ready` state before the fault is launched. The fault reports a precheck failure otherwise.
- **Chaos infrastructure isolation:** The chaos infrastructure pods are not scheduled on the node you are about to take down. If they are evicted along with everything else, the fault loses observability and may fail to restart the kubelet.

### PermissionsDirect link to heading(permissions)

The fault runs a privileged helper pod as root, so the cluster must allow privileged pods in the chaos runner namespace. The fault runs on a cluster-scoped install with only the .

Go to [Kubernetes fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) for the core rules and the container privileges each fault needs.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Kubelet service kill to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`TOTAL_CHAOS_DURATION`

Duration the kubelet stays stopped before it is restarted, in seconds.

`60`

**Targeting**

`TARGET_NODE`

Name of the node whose kubelet to stop.

`""`

`NODE_LABEL`

Label selector for choosing the target node when `TARGET_NODE` is not set. Go to to read more.

`""`

`SEQUENCE`

When multiple nodes match the label selector, kill kubelets `parallel` \(all at once\) or `serial` \(one after another\).

`parallel`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

**Default duration crosses the eviction window only partially**

With the default `TOTAL_CHAOS_DURATION` of 60 seconds, the node will flip to `NotReady` \(after roughly 50 seconds of missed lease renewals\), but pods typically will not be evicted because the default `tolerationSeconds` is 300 seconds. To exercise the eviction path, raise `TOTAL_CHAOS_DURATION` to at least 400 seconds, or set lower `tolerationSeconds` on the workloads under test.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault stops the kubelet service on the target node for the configured duration, so the node stops sending heartbeats and the control plane treats the node as unreachable; the service is restarted automatically at the end of the fault.

The cluster cannot tell the difference between a kubelet that has been stopped and a kubelet that has lost its network. Both produce the same signal: node lease renewals stop. The eviction path is therefore identical to [Node network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-network-loss.md):

Stage

What happens

Stop

The kubelet stops on the target node. Application containers keep running because they are managed by the container runtime, not the kubelet.

Lease expiry

After roughly `node-monitor-grace-period` \(40 to 50 seconds\), the controller-manager flips the node to `Ready=Unknown` and applies the `node.kubernetes.io/unreachable:NoExecute` taint.

Eviction

Pods tolerate the taint for `tolerationSeconds: 300` by default. After that, the taint manager evicts them. Deployment pods reschedule on other Ready nodes.

Restart

At the end of `TOTAL_CHAOS_DURATION`, the kubelet is started again. It renews its lease, the controller-manager removes the taint, and the node is `Ready` again.
- The application containers on the node keep running while the kubelet is stopped. The container runtime \(`containerd` or equivalent\) owns them; the kubelet only watches them.
- Liveness and readiness probes are executed by the kubelet, so they stop firing while it is down. Container restarts triggered by failing probes do not happen during the outage.
- New pod placement on the node is blocked because the scheduler cannot get the node's status and the kubelet cannot acknowledge admission. Pods already scheduled but not yet started by the kubelet may remain in `ContainerCreating`.
- The `NotReady` transition and the `NoExecute` taint follow the same defaults as a network partition: roughly 50 seconds for `node-monitor-grace-period` and 300 seconds for `tolerationSeconds`.
- When the kubelet restarts, it picks up the existing containers via the container runtime and resumes managing them. It does not recreate anything that was already running. Probes resume firing immediately.
- StatefulSet pods that were evicted but whose containers are still alive on the node leave the controller in an awkward state when the kubelet returns: the controller sees a `Terminating` pod that the kubelet now reports as `Running`. Force-delete is usually required to reconcile.

### Signals to watchDirect link to heading(signals-to-watch)

A useful experiment captures signals from three layers. Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer automatically:
- **Cluster state:** Run `kubectl get node <name> -w` to confirm the `NotReady` → `Ready` cycle and `kubectl get pods --field-selector spec.nodeName=<name> -o wide -w` to track eviction. Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) or the [node status check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/kubernetes/node-status-check.md) template to validate that the node returns to `Ready` within your acceptable window.
- **Application service-level indicators:** Watch error rate and request availability for workloads whose pods are on the affected node. The signal that matters is whether traffic continued to flow \(because the containers themselves are still running\) or whether the eviction took out enough replicas to break the workload. Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) for direct endpoint health.
- **Platform signals:** Track PV attach/detach metrics, controller-manager taint events, and kubelet logs once it returns. Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) or an [APM probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) to fail the experiment when the node does not return to `Ready` within the expected window.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm that the kubelet is actually stopped:
1. Watch the node transition to `NotReady`.
Expect `Ready` → `NotReady` within roughly one minute, then `NotReady` → `Ready` after `TOTAL_CHAOS_DURATION` ends.
2. **Inspect kubelet status on the node** \(from a debug pod\):
While the fault is active, the status should be `inactive (dead)`. After the fault, it should return to `active (running)`.
3. Verify application containers kept running.
The user-workload containers should remain in the runtime's process list while the kubelet is stopped, even though the kubelet's view of them is frozen.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** When `TOTAL_CHAOS_DURATION` elapses, the kubelet is started again. Lease renewals resume within seconds, the controller-manager removes the `NoExecute` taint, and the node returns to `Ready`.
- **Evicted Deployment pods do not migrate back:** Pods that were evicted during the outage stay on the replacement nodes the scheduler placed them on.
- **Terminating StatefulSet pods:** Force-delete to release the StatefulSet identity slot:
- **Pods stuck in**`ContainerCreating`**:** Pods scheduled onto the node during the outage may stay in `ContainerCreating` until the kubelet returns. They normally proceed automatically once it does.
- **If automated cleanup did not complete:** The kubelet may stay stopped past `TOTAL_CHAOS_DURATION`. Start it manually:
- **Abort the experiment early:** Stop the experiment from Harness Chaos Studio. The kubelet is started back up before the chaos pod exits.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Serverless Kubernetes \(EKS Fargate, ACI virtual nodes, GKE Autopilot\):** Fargate and ACI virtual nodes do not expose a manageable kubelet. GKE Autopilot does not allow the privileged `hostPID` access the fault requires.
- **Nodes where kubelet is not managed as a host-level service:** Some distributions run the kubelet as a static-pod manifest managed by the container runtime, or under a non-standard init system. The fault cannot stop kubelet cleanly on those nodes.
- **Windows nodes:** Kubelet on Windows is managed differently than on Linux distributions and is not supported by the fault. Use a Windows-equivalent fault.
- **Single-node clusters:** Stopping the kubelet on the only node takes the entire cluster control plane down for the duration. The chaos infrastructure itself loses observability.
- **Co-located chaos infrastructure:** If the chaos infrastructure pods live on the affected node, they may be evicted by the `NoExecute` taint long before they can restart the kubelet. Schedule chaos infrastructure on a node outside the blast radius.
- **Short durations only:** At the default `TOTAL_CHAOS_DURATION` of 60 seconds, you observe the `NotReady` transition but not pod eviction \(which requires crossing `tolerationSeconds: 300`\). To test eviction, raise the duration beyond 5 minutes or lower the workload's `tolerationSeconds`.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Kubelet service kill experiment stays Pending or never starts

Inspect the chaos pods with `kubectl describe pod <chaos-pod> -n <chaos-namespace>`. The most common causes are taints on the target node that the chaos pods do not tolerate, a Pod Security admission policy blocking privileged or `hostPID` pods, or insufficient capacity on the node. Add the required tolerations, run in a namespace with the `privileged` Pod Security level, or free resources on the node.

Kubelet service kill reports 'Unit kubelet.service not loaded' on the target node

The node does not run the kubelet as a systemd service, or the unit is named differently \(some distributions use `kubelet.target` or a wrapper unit\). SSH or `kubectl debug` into the node and run `systemctl list-units | grep -i kubelet` to find the correct unit. The fault does not currently support runtime-specific kubelet wrappers; use Node restart for those distributions.

Node does not return to Ready after Kubelet service kill completes

Automated cleanup did not complete \(often because the chaos pod was evicted by the `NoExecute` taint before it could restart the kubelet\). Start the kubelet manually with `kubectl debug node/<target-node> -it --image=ubuntu -- chroot /host bash -c 'systemctl start kubelet'`, then check `journalctl -u kubelet` on the node for startup errors. For future runs, ensure chaos infrastructure is scheduled on a different node.

Pods on the target node were not evicted during Kubelet service kill

The default `TOTAL_CHAOS_DURATION` of 60 seconds is shorter than the default pod `tolerationSeconds` of 300 seconds. Pods notice the `NotReady` transition but the taint manager does not evict them within the experiment window. To test eviction, raise `TOTAL_CHAOS_DURATION` above 400 seconds or set lower `tolerationSeconds` on the workloads under test.

StatefulSet pods stay Terminating after Kubelet service kill recovers

When the kubelet returns, it sees existing containers and reports them as `Running`, but the StatefulSet controller already marked the pod as `Terminating` during the outage. The controller will not recreate a pod that still exists with the same identity. Force-delete with `kubectl delete pod <pod-name> -n <namespace> --force --grace-period=0`, then confirm the new pod takes over cleanly.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Node restart](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-restart.md): Full node reboot. Same `NotReady` cascade but containers are killed too. Use it to test sudden node loss including container state loss.
- [Node network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-network-loss.md): Same `NotReady` cascade caused by network partition rather than missing kubelet. Use it to test partition-handling specifically.
- [Node drain](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-drain.md): Graceful eviction respecting PodDisruptionBudget \(PDB\). Use it to test the planned-maintenance path.

| [Previous Node](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node.md) | [Next Node CPU Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-cpu-hog.md) |

Last updated 13 days ago

Was this helpful?
```bash
kubectl get node <target-node> -w
```
```bash
kubectl debug node/<target-node> -it --image=ubuntu -- chroot /host \

 bash -c "systemctl status kubelet"
```
bash -c "crictl ps | head"
```
```bash
kubectl delete pod <pod-name> -n <namespace> --force --grace-period=0
```
 bash -c "systemctl start kubelet"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Kubelet service kill stops the kubelet on a target node for a configurable duration. Without a running kubelet, the node lease stops renewing, the controller-manager marks the node `NotReady`, and the taint manager evicts the pods. When the fault duration ends, the kubelet is started again and the node rejoins the cluster.

Use Kubelet service kill to simulate a kubelet-only outage: a misconfigured upgrade that breaks the kubelet binary, a configuration push that crashes the kubelet on startup, or an operator stopping the kubelet for in-place maintenance. The cluster's reaction is similar to a network partition or a sudden reboot, but the node itself stays up and recovers faster.

Property

Value

**Fault ID**

`kubelet-service-kill`

**Target**

A Kubernetes node

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except GKE Autopilot

**Reversible**

Yes. The fault starts the kubelet again when it ends.