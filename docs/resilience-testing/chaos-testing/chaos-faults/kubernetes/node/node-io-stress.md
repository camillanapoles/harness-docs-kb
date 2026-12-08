---
title: "node-io-stress"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-io-stress.md
depth: 5
in_degree: 5
out_degree: 12
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Ephemeral-storage eviction:** When disk fills past the kubelet's `ephemeral-storage` eviction threshold, do pods that exceed their request get evicted in the expected order?
- **Log shipper and tail behavior:** When disk write latency spikes, do log shippers back-pressure cleanly, or do they drop logs and hide signal during the very incident you would want to investigate?
- **Etcd write tolerance on small clusters:** On clusters where etcd shares a disk with workloads, does the I/O storm cause etcd write latency to spike and leader elections to flap?
- **Container image pulls under disk pressure:** When the container runtime is competing for I/O, do image pulls back off cleanly or do they time out and trigger a pull loop?
- **Application performance under slow disk:** Do disk-bound services \(databases, search indexers, write-ahead logs\) degrade gracefully, or does throughput collapse beyond the disk's ceiling?
- **Persistent volume isolation:** When the node's filesystem is hot, do pods backed by their own PVs stay isolated, or do they degrade because the underlying storage shares queues?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later is installed in the target cluster. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **Privileged pods allowed:** The cluster lets you schedule privileged pods in the chaos namespace. The fault needs to write against the host filesystem.
- **Container runtime access:** The chaos infrastructure can reach the container runtime on the target nodes. The default `containerd` socket path is mounted automatically.
- **Node readiness:** Target nodes are in `Ready` state before the fault is launched. The fault reports a precheck failure otherwise.
- **Sufficient free disk space:** The fault writes large temp files. If you set `FILESYSTEM_UTILIZATION_BYTES` higher than the node has free, the fault may fill the disk and trigger unintended eviction. Inspect free space with `kubectl describe node <name>` \(look at `ephemeral-storage`\) before tuning.
- **Workloads have ephemeral-storage requests and limits:** Without ephemeral-storage requests, the kubelet cannot rank pods for eviction by ephemeral-storage usage.

### PermissionsDirect link to heading(permissions)

The fault runs a privileged helper pod as root, so the cluster must allow privileged pods in the chaos runner namespace. The fault runs on a cluster-scoped install with only the .

Go to [Kubernetes fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) for the core rules and the container privileges each fault needs.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Node I/O stress to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`FILESYSTEM_UTILIZATION_PERCENTAGE`

Disk to consume as a percentage of free space on the node's filesystem.

`10`

`FILESYSTEM_UTILIZATION_BYTES`

Disk to consume as an absolute value in GB. Mutually exclusive with `FILESYSTEM_UTILIZATION_PERCENTAGE`.

`""`

`NUMBER_OF_WORKERS`

Number of parallel writers used to drive disk pressure. Higher values produce more concurrent I/O.

`4`

`VM_WORKERS`

Number of parallel memory writers used to drive memory churn alongside disk I/O.

`1`

`CPU`

CPU cores allocated to the fault on the target node. Raise this if you observe the fault itself getting CPU-starved.

`TOTAL_CHAOS_DURATION`

Duration of the fault in seconds.

`60`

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

**Choose percentage or absolute bytes, not both**

`FILESYSTEM_UTILIZATION_PERCENTAGE` and `FILESYSTEM_UTILIZATION_BYTES` are mutually exclusive. If both are set, `FILESYSTEM_UTILIZATION_PERCENTAGE` wins. The default 10% reproduces bandwidth and IOPS pressure without filling the disk. Use absolute byte values only when you want to cross the kubelet's `nodefs.available` eviction threshold deliberately.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault drives sustained disk I/O against the target node's filesystem for the configured duration, consuming a specified percentage of free space, so workloads sharing the node experience I/O contention and storage-latency spikes.

The fault has two distinct failure shapes depending on how you tune it:

Tuning

Primary failure mode

Default \(`FILESYSTEM_UTILIZATION_PERCENTAGE=10`, many workers\)

Bandwidth/IOPS saturation. Writes slow down; nothing fills up.

Large `FILESYSTEM_UTILIZATION_BYTES` close to free space

Disk fills, `nodefs.available` drops past the kubelet's eviction threshold, pods are evicted in ephemeral-storage usage order.
- The helper writes temp files in its own directory and continuously read/writes through them. When `TOTAL_CHAOS_DURATION` elapses, the files are removed and the disk space is reclaimed.
- I/O is shared across every process on the node. Application write latency depends on how the storage stack handles parallelism: SSDs absorb more than HDDs; EBS gp3 is bound by provisioned IOPS rather than physical limits.
- On clusters where etcd shares the same disk as workload nodes \(rare in production, common in development\), the fault can cause etcd write latency to spike and trigger leader re-elections.
- When `nodefs.available` drops below the eviction threshold, the kubelet evicts pods that exceed their `ephemeral-storage` request. Among those, `BestEffort` pods \(which have no request\) are evicted first, then `Burstable` pods exceeding their request.
- The kubelet keeps renewing its lease as long as it can write to its log directory. Saturating I/O to the point that lease writes stall is unusual and indicates the disk is the bottleneck for everything else on the node too.

**I/O stress is local**

The fault stresses the local node's disk. The fault does not affect remote storage \(S3, GCS, networked databases\) unless the application caches data on the local disk before sending it remotely.

### Signals to watchDirect link to heading(signals-to-watch)

A useful experiment captures signals from three layers. Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer automatically:
- **Cluster state and eviction:** Run `kubectl get events --field-selector reason=Evicted -n <namespace> -w` to see eviction in real time. Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) to validate that critical pods stay `Running`.
- **Application service-level indicators:** Watch error rate, p99 write latency, and queue depth for disk-bound workloads on the affected node. Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) for endpoint health, or a custom probe on application metrics like database write commit time.
- **Disk and runtime metrics:** Track `node_disk_io_time_seconds_total`, `kubelet_volume_stats_available_bytes`, and image pull failure counts. Use a [Prometheus probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) or an [APM probe](../../../../../resilience-testing/chaos-testing/probes/apm-probes.md) to fail the experiment when disk saturation crosses an unacceptable ceiling.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm that disk pressure is reaching the node:
1. **Watch disk I/O on the node.** From a privileged debug pod on the affected node:
`%util` should approach 100% and `await` should rise. If both are near baseline, the fault is not driving I/O on this device.
2. Watch for eviction events \(when running with `FILESYSTEM_UTILIZATION_BYTES`\).
Expect events with reason `Evicted` and a message referencing `DiskPressure` or `ephemeral-storage` once the disk fills past the threshold.
3. **Measure application write latency.** Open the dashboard for any disk-bound service on the affected node and confirm write latency has stepped up. If you do not see the step, the application's writes may go to a separate PV that has its own queue.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** When `TOTAL_CHAOS_DURATION` elapses, the fault releases the disk and removes its temp files. Disk I/O returns to baseline within a few seconds.
- **Evicted pods reschedule:** Pods that were evicted during the fault are scheduled on other Ready nodes by the scheduler. They are not placed back on the recovered node automatically.
- **Containers that crashed on write failures may need restart:** Applications that treat a `EIO` or `ENOSPC` as fatal may be in `CrashLoopBackOff`. Investigate logs and decide whether to retry or roll back.
- **If automated cleanup did not complete:** Temp files in `/tmp` on the affected node may need to be removed. Reboot the node, or have your admin clean `/tmp` and confirm with `df -h /` that free space has returned to baseline.
- **Abort the experiment early:** Stop the experiment from Harness Chaos Studio. Cleanup runs before the chaos pod exits.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Serverless Kubernetes \(EKS Fargate, ACI virtual nodes, GKE Autopilot\):** The platforms do not expose real nodes or allow the privileged access the fault needs.
- **Windows nodes:** The fault is supported on Linux nodes only.
- **Single-node clusters or co-located chaos infrastructure:** If the chaos infrastructure pods live on the saturated node and depend on disk writes, the experiment may lose observability. Schedule chaos infrastructure on a node outside the blast radius.
- **Networked storage only:** If your workloads write exclusively to networked persistent volumes \(EBS, NFS, Ceph\), local disk pressure may produce little observable signal at the application layer. Use a workload that writes locally, or stress the storage backend directly.
- **Production etcd on shared disks:** If etcd shares a disk with workloads in production, the fault can destabilize the control plane. Confirm topology before running.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Node I/O stress experiment stays Pending or never starts

Inspect the chaos pods with `kubectl describe pod <chaos-pod> -n <chaos-namespace>`. The most common causes are taints on the target node that the chaos pods do not tolerate, insufficient ephemeral storage to schedule the chaos pod, or a Pod Security admission policy blocking privileged pods. Add the required tolerations, free disk space on the node, or run in a namespace with the `privileged` Pod Security level.

Node I/O stress runs but disk metrics show no change on the target node

The fault may not be driving I/O on the disk you are measuring. Confirm with `iostat` on the node that the load is on the expected device, increase `NUMBER_OF_WORKERS` to drive more pressure, or check that the chaos pod is scheduled on the intended target node.

Node disk fills during Node I/O stress and pods are evicted with DiskPressure

This is the expected behavior when `FILESYSTEM_UTILIZATION_BYTES` is set close to or above the node's free space. To prevent disk-fill eviction in future runs, use `FILESYSTEM_UTILIZATION_PERCENTAGE` \(which targets bandwidth/IOPS\) or set `FILESYSTEM_UTILIZATION_BYTES` well below the available `ephemeral-storage` value that `kubectl describe node <node>` reports.

Etcd reports slow disk warnings during Node I/O stress on a small cluster

Etcd is sharing the disk that the I/O stress is hitting. In production, etcd should be on a dedicated disk; in development this is a known limitation. Reduce `NUMBER_OF_WORKERS`, lower `FILESYSTEM_UTILIZATION_PERCENTAGE`, or schedule the fault to a worker node where etcd is not co-located.

Temp files remain on the node after Node I/O stress completes

Automated cleanup did not complete \(for example because of an out-of-memory event or because the experiment was aborted\). Reboot the affected node, or have your admin clean leftover temp files in `/tmp` on the node. Verify with `df -h /` that free space has returned to baseline.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Node CPU hog](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-cpu-hog.md): Same blast-radius shape but applies CPU pressure. Use it to test throttling rather than disk saturation.
- [Node memory hog](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-memory-hog.md): Same blast-radius shape but applies memory pressure. Use it to test eviction by `memory.available`.
- [Disk fill](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/disk-fill.md) and [Filesystem fill](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/fs-fill.md): Scope disk pressure to a single pod's ephemeral storage rather than the whole node.

| [Previous Node Drain](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-drain.md) | [Next Node Memory Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-memory-hog.md) |

Last updated 13 days ago

Was this helpful?
```bash
kubectl debug node/<target-node> -it --image=ubuntu -- chroot /host \

 bash -c "iostat -xz 2 5"
```
```bash
kubectl get events --field-selector reason=Evicted --all-namespaces -w
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Node I/O stress drives sustained disk I/O pressure on a target node for a configurable duration. Every workload that touches the disk competes for bandwidth and IOPS: application pods writing logs or data, the kubelet writing its own logs and lease state, the container runtime pulling images, and \(on single-disk clusters\) etcd.

Use Node I/O stress to simulate a disk-saturated neighbor: a misbehaving log shipper, an ETL job writing temp files faster than they can be flushed, or a node whose underlying disk has hit its provisioned IOPS ceiling.

Property

Value

**Fault ID**

`node-io-stress`

**Target**

Kubernetes nodes

**Failure type**

Resource

**Chaos infrastructure**

Kubernetes

**Supported environments**

All except GKE Autopilot

**Reversible**

Yes. The fault stops the IO load and removes its files when it ends.