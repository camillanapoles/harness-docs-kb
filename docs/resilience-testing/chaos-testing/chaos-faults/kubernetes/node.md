---
title: "node"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/node.md
depth: 4
in_degree: 2
out_degree: 12
images_b64: 0
---
## FaultsDirect link to heading(faults)

Fault

What it does

Failure type

Reversible

[Kubelet service kill](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/kubelet-service-kill.md)

Stops the kubelet on a node

State

Yes

[Node CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-cpu-hog.md)

Consumes CPU on the target nodes

Resource

[Node drain](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-drain.md)

Cordons a node and evicts its pods

[Node I/O stress](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-io-stress.md)

Generates disk IO load on the target nodes

[Node memory hog](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-memory-hog.md)

Consumes memory on the target nodes

[Node network latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-network-latency.md)

Adds latency to network traffic on the target nodes

Network

[Node network loss](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-network-loss.md)

Drops a percentage of packets on the target nodes

[Node restart](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-restart.md)

Reboots a node over SSH

Partial

[Node taint](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-taint.md)

Taints nodes so pods without a matching toleration are not scheduled or are evicted
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A node fault fails with a forbidden error on nodes

Node faults need cluster-scoped permissions on `nodes`, which a namespace-scoped chaos infrastructure does not have. Install the infrastructure in cluster scope, or add a ClusterRole for the node rules. Go to [Kubernetes fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) to review them.

A node fault does not run on a managed node pool

Some managed offerings, such as GKE Autopilot, do not allow privileged helper pods or node-level changes. Check the fault's **Supported environments** row, and go to to review platform support.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Kubernetes fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md) to check the cluster-scoped RBAC that node faults need.
- Go to [Pod](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod.md) to test a single workload without involving its node.

| [Previous Time Chaos](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/time-chaos.md) | [Next Kubelet Service Kill](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/kubelet-service-kill.md) |

Last updated 13 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Node faults act on a cluster node and, through it, on every pod scheduled there. Use them to test rescheduling, PodDisruptionBudgets, and cluster capacity when a node is drained, stressed, or lost.