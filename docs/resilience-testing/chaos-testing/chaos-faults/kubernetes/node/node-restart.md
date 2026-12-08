---
title: "node-restart"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-restart.md
depth: 5
in_degree: 6
out_degree: 17
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Stateful workload recovery:** Do databases, message brokers, and StatefulSet replicas \(PostgreSQL, Kafka, Cassandra, etcd\) survive a node loss, recover leader election, and resume serving without data loss?
- **PodDisruptionBudget under sudden loss:** PodDisruptionBudgets \(PDBs\) do not protect against ungraceful node loss. Does your workload have enough replicas distributed across enough nodes to absorb a single-node failure?
- **Cluster autoscaler reaction:** When a node disappears and capacity drops, does the cluster autoscaler add a replacement, and how long does that take?
- **DaemonSet behavior on reboot:** Do critical DaemonSets \(CNI agent, log shipper, monitoring agent\) come back cleanly when the kubelet rejoins?
- **Resource budgeting and topology constraints:** Do pods reschedule onto nodes that satisfy their topology constraints \(zone spread, anti-affinity\), or do they stay `Pending` because no other node fits?
- **Persistent volume reattachment:** Do PVs detach from the rebooting node and reattach to the rescheduling node within an acceptable window, especially for cloud block storage \(EBS, PD, Disk\)?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later is installed in the target cluster. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **SSH key secret in Harness Secret Manager:** The OpenSSH private key for `SSH_USER` is stored as a **File Secret** in Harness Secret Manager. Go to [Add and reference file secrets](../../../../../harness-platform/use-harness-platform/secrets/add-file-secrets.md) to upload the key file, and reference the secret identifier when you tune the experiment. The matching public key must be installed under `SSH_USER`'s `~/.ssh/authorized_keys` on every node you intend to target.
- **Network reachability:** The chaos infrastructure pod can reach the target node's internal IP on SSH \(port 22 by default\). On managed Kubernetes with public-only ingress, this may require a VPN, bastion host, or running the chaos infrastructure inside the same VPC.
- **Sudoers configuration:** The `SSH_USER` can run the `REBOOT_COMMAND` without an interactive password prompt \(typically via `NOPASSWD` in `/etc/sudoers`\).
- **Node readiness:** Target nodes are in `Ready` state before the fault is launched. The fault reports a precheck failure otherwise.
- **Chaos infrastructure isolation:** The chaos infrastructure pods are not scheduled on the node you are about to reboot. If they are evicted along with everything else, the fault loses observability and may not detect recovery.

### PermissionsDirect link to heading(permissions)

The fault runs its helper pod as root, but not as a privileged pod. The fault runs on a cluster-scoped install with only the .

Go to [Kubernetes fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) for the core rules and the container privileges each fault needs.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Node restart to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`REBOOT_COMMAND`

Command executed over SSH to reboot the node. The trailing `; true` ensures the SSH session exits cleanly when the connection drops mid-reboot.

`sudo systemctl reboot; true`

`TOTAL_CHAOS_DURATION`

Maximum time \(in seconds\) the fault waits for the node to reboot and rejoin.

`60`

**Targeting**

`TARGET_NODE`

Name of the node to reboot.

`""`

`TARGET_NODE_IP`

Internal IP of the target node. If empty, the fault derives the IP from `TARGET_NODE`.

`""`

`NODE_LABEL`

Label selector for choosing the target node when `TARGET_NODE` is not set. Go to to read more.

`""`

**SSH connection**

`SSH_USER`

User account to SSH into the node as.

`root`

`NODE_RESTART_AUTHENTICATION_SECRET`

Reference to the **File Secret** in Harness Secret Manager that holds the OpenSSH private key for `SSH_USER`. Go to [Add and reference file secrets](../../../../../harness-platform/use-harness-platform/secrets/add-file-secrets.md) to create it.

required

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

**Reboot, not graceful drain**

The fault does not cordon, drain, or respect PDBs. Pods on the target node are killed when the node reboots, with whatever in-flight state they had. Use [Node drain](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-drain.md) when you want graceful eviction; use Node restart when you want to test the cluster's reaction to sudden loss.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault reboots the target node by issuing a configurable restart command, simulating a sudden host failure so the cluster's failover, rescheduling, and persistent-storage reattachment paths are exercised.

The reboot is sudden from the cluster's perspective. The pod eviction path is the same as a network partition \(taint manager \+ `tolerationSeconds`\), but the cause is a missing kubelet rather than a missing network:

Stage

What happens

Reboot

The target node starts shutting down.

Lease expiry

Kubelet stops renewing the node lease. After `node-monitor-grace-period` \(default 40 to 50 seconds\), the controller-manager flips the node to `Ready=Unknown` and applies the `node.kubernetes.io/unreachable:NoExecute` taint.

Pod eviction

Pods tolerate the taint for `tolerationSeconds: 300` by default. After that, the taint manager evicts them. Deployment pods reschedule on other Ready nodes. StatefulSet pods that share PV identity stay `Terminating` until the node rejoins or you force-delete.

Node returns

When the node boots and the kubelet renews its lease, the controller-manager removes the taint and the node is `Ready` again.
- The reboot is hard. Application pods do not receive `SIGTERM` cleanly because the kubelet itself is going down with the node. Any in-flight state that was not already persisted is lost.
- The taint and eviction path is identical to [Node network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-network-loss.md). The controller-manager cannot distinguish a rebooted node from a partitioned node; in both cases the node lease stops renewing.
- `Deployment` pods are recreated on other Ready nodes. `StatefulSet` pods remain `Terminating` because the StatefulSet controller will not recreate a pod that still exists with the same identity; you must force-delete it to reclaim the slot.
- Pods bound to local persistent volumes or `hostPath` storage cannot reschedule and remain `Pending` until the node returns.
- The window for the node to come back is bounded by `TOTAL_CHAOS_DURATION`. If the boot takes longer \(large kernel updates, slow hardware, hypervisor delays\), the fault marks itself as failed even though the node may rejoin moments later.

**Exact timings vary by cluster**

Both `node-monitor-grace-period` and the default toleration seconds are kube-controller-manager flags. Managed Kubernetes providers and hardened clusters often tune them. Use the numbers above as defaults rather than guarantees.

### Signals to watchDirect link to heading(signals-to-watch)

A useful experiment captures signals from three layers. Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer automatically:
- **Cluster state:** Run `kubectl get node <name> -w` to confirm the `NotReady` → `Ready` cycle, and `kubectl get pods -o wide --field-selector spec.nodeName=<name> -w` to track eviction. Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) or the [node status check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/kubernetes/node-status-check.md) template to validate the node returns to `Ready` within your acceptable window.
- **Application service-level indicators:** Watch error rate and request availability for workloads whose pods were on the affected node. The signal that matters is whether replicas elsewhere absorbed the traffic and how long the disruption lasted. Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) for direct endpoint health.
- **Platform signals:** Track persistent volume attach/detach metrics, autoscaler scale-up events if any, and storage operation latency. Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) or an [APM probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) to fail the experiment when storage operations exceed your safe ceiling.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm that the reboot is actually happening:
1. Watch the node transition to `NotReady`.
Expect `Ready` → `NotReady` within roughly one minute of the reboot command, then `NotReady` → `Ready` once the node boots back.
2. Watch pod status on the affected node.
Pods should transition to `Terminating` after the toleration window, then disappear \(Deployment\) or stay `Terminating` \(StatefulSet without force-delete\).
3. Confirm node recovery.
Once the kubelet rejoins, `Ready=True` should return and the `NoExecute` taint should be removed.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its own change when it ends, but not everything it disrupted. Observe the following cases:
- **End of duration:** When the node rejoins the cluster, the kubelet renews its lease and the controller-manager removes the `NoExecute` taint. The node is schedulable again.
- **Evicted Deployment pods do not migrate back:** Pods that were evicted during the reboot stay on the replacement nodes.
- **Terminating StatefulSet pods:** Force-delete to release the StatefulSet identity slot once you confirm the underlying storage is detached cleanly:
- **Pods stuck**`Pending`**:** If your cluster lacks capacity on other nodes, evicted pods may sit in `Pending` until the rebooted node returns and they get scheduled back, or until the cluster autoscaler adds capacity.
- **Pods bound to local storage:** PV-bound pods on local disks or `hostPath` cannot reschedule. They will return when the node returns, with their data intact if the disk survived the reboot.
- **If the node does not come back:** Check the cloud-provider console or hypervisor for failed boot. The chaos infrastructure cannot remedy a node that does not boot.
- **Abort the experiment early:** You cannot abort a reboot that has already executed. Once the `REBOOT_COMMAND` runs over SSH, the node will reboot regardless of whether you stop the experiment.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **GKE Autopilot, EKS Fargate, ACI virtual nodes:** The environments do not expose nodes you can SSH into. Use cloud-provider VM stop faults if available.
- **Single-node clusters:** A reboot of the only node takes the entire cluster down for the duration of the boot. The chaos infrastructure itself goes with it.
- **Co-located chaos infrastructure:** If the chaos infrastructure pods live on the node being rebooted, the experiment loses observability. Schedule chaos infrastructure on a node outside the blast radius.
- **Nodes without sudo/NOPASSWD or with hardened SSH:** SSH key-only access without `NOPASSWD` for the reboot command causes the fault to hang waiting on a password prompt.
- **Long boot times:** If your nodes take longer than `TOTAL_CHAOS_DURATION` to boot, the fault is marked as failed even when the node eventually rejoins. Raise `TOTAL_CHAOS_DURATION` to fit your boot envelope.
- **Workloads that lose data on hard kill:** Applications that rely on graceful shutdown \(`SIGTERM`\) to flush state will lose that state. Use [Node drain](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-drain.md) for testing graceful eviction; use Node restart only when sudden loss is the failure mode you intend to test.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Node restart fails immediately with SSH authentication or 'Permission denied \(publickey\)'

The private key referenced from Harness Secret Manager does not match a public key in `SSH_USER`'s `authorized_keys` on the target node. Verify the File Secret in the Harness UI, then SSH manually with the same key from a workstation to confirm the credentials work. Re-run `ssh-copy-id` if the public key is missing on the node.

Node restart times out waiting for SSH connection

The chaos infrastructure pod cannot reach the target node's SSH port. Confirm the node's internal IP with `kubectl get node <target-node> -o wide` \(look at the `INTERNAL-IP` column\) and test reachability from inside a debug pod in the chaos namespace. On managed Kubernetes with private-only nodes you may need a bastion host or a VPN.

Node restart command runs but the node does not actually reboot

`REBOOT_COMMAND` ran but the user lacked sudo permission. Verify `NOPASSWD` sudo is configured for `SSH_USER` for the specific command. Check `/etc/sudoers.d/` on the node. As a workaround, add a `NOPASSWD` sudoers entry for the exact `REBOOT_COMMAND`, such as `sudo /sbin/reboot`, so the command runs without a password prompt.

Node does not return to Ready within TOTAL\_CHAOS\_DURATION

The node may take longer to boot than the experiment allows \(kernel updates, slow hardware, hypervisor queue\). Check the cloud-provider console to confirm boot status. For future runs, raise `TOTAL_CHAOS_DURATION` above your worst-case boot time. The experiment marks itself failed but the node typically still rejoins shortly after.

StatefulSet pods stay Terminating after Node restart even after the node returns to Ready

The StatefulSet controller will not recreate a pod that still exists with the same identity. Force-delete the `Terminating` pod with `kubectl delete pod <pod-name> -n <namespace> --force --grace-period=0`, then confirm the PV detaches and the new pod takes over. If the PV is on cloud block storage, verify with the provider's console that detach completed.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Node drain](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-drain.md): Graceful eviction respecting PDB. Use it to test the planned-maintenance path.
- [Node network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-network-loss.md): Same eviction sequence \(taint \+ tolerationSeconds\) but the node stays up. Use it to test partition-handling without an actual reboot.
- [Kubelet service kill](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/kubelet-service-kill.md): Same `NotReady` signal but kubelet alone is stopped, not the whole node. Faster to recover.
- [ec2-stop-by-id](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-id.md), [gcp-vm-instance-stop](../../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-instance-stop.md), [azure-instance-stop](../../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-stop.md): Cloud-provider equivalents that do not require SSH.

| [Previous Node Network Loss](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-network-loss.md) | [Next Node Taint](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-taint.md) |

Last updated 12 days ago

Was this helpful?
```bash
kubectl get node <target-node> -w
```
```bash
kubectl get pods --field-selector spec.nodeName=<target-node> -o wide -w
```
```bash
kubectl describe node <target-node> | grep -E 'Conditions:|Ready'
```
```bash
kubectl delete pod <pod-name> -n <namespace> --force --grace-period=0
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Node restart reboots a target node by invoking the configured `REBOOT_COMMAND` on it. The kubelet stops, the node's lease expires, the controller-manager marks the node `NotReady`, and the taint manager eventually evicts the pods. After the node boots back up, the kubelet rejoins the cluster and the node becomes `Ready` again.

Use Node restart to simulate sudden node loss: a power event, an unexpected reboot triggered by a kernel update, a hypervisor failover, or a misbehaving daemon that crashes the kernel.

**Prefer cloud-provider alternatives on managed Kubernetes**

For managed Kubernetes services, prefer the cloud-provider VM stop faults over node-restart. The faults do not require SSH access and integrate with the cloud provider's API directly.
- **Amazon EKS:** Use [ec2-stop-by-id](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-id.md) or [ec2-stop-by-tag](../../../../../resilience-testing/chaos-testing/chaos-faults/aws/ec2/ec2-stop-by-tag.md).
- **Google GKE:** Use [gcp-vm-instance-stop](../../../../../resilience-testing/chaos-testing/chaos-faults/gcp/gcp-vm-instance-stop.md).
- **Azure AKS:** Use [azure-instance-stop](../../../../../resilience-testing/chaos-testing/chaos-faults/azure/azure-instance-stop.md).

Property

Value

**Fault ID**

`node-restart`

**Target**

A Kubernetes node

**Failure type**

State

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except GKE Autopilot

**Reversible**

Partial. The node rejoins the cluster after the reboot, but evicted pods stay where they were rescheduled.