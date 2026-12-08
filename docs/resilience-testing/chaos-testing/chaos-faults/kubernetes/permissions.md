---
title: "permissions"
path: /resilience-testing/chaos-testing/chaos-faults/kubernetes/permissions.md
depth: 4
in_degree: 18
out_degree: 17
images_b64: 0
---
## Core permissionsDirect link to heading(core-permissions)

Every Kubernetes fault relies on the following rules. The rules are part of the least-privilege manifests on the Cluster permissions page, so a service account bound to those manifests can run every fault that is not listed under .

Resource \(`apiGroup`\)

Verbs

Why it is needed

`pods` \(`""`\)

`create`, `delete`, `get`, `list`, `patch`, `update`, `watch`, `deletecollection`

Resolve target pods, and create and monitor the helper pod that injects the fault

`pods/log` \(`""`\)

`get`, `list`, `watch`

Stream helper pod logs to the experiment run

`pods/exec` \(`""`\)

`create`, `get`, `list`, `watch`

Run commands inside the helper pod

`secrets`, `configmaps` \(`""`\)

In the chaos runner namespace only: hold the credentials and configuration a helper pod mounts, such as TLS certificates for API faults, Redis credentials, and the Node restart SSH key

`jobs` \(`batch`\)

In the chaos runner namespace only: create and monitor helper jobs

`events` \(`""`\)

Detect when the chaos runner and the target pods reach steady state

`deployments`, `replicasets`, `daemonsets`, `statefulsets` \(`apps`\)

Resolve the parent workload of each target pod

`replicationcontrollers`, `services` \(`""`\)

Resolve parent resources of legacy workloads and services

`deploymentconfigs` \(`apps.openshift.io`\)

`get`, `list`

Resolve parent workloads on OpenShift. Needed only on OpenShift.

`rollouts` \(`argoproj.io`\)

Resolve Argo Rollouts as parent workloads. Needed only when Argo Rollouts is installed.

**Grant events in every target namespace**

The chaos runner watches events to decide whether the target pods are in steady state. Without `get`, `list`, and `watch` on `events` in each namespace where chaos runs, the experiment fails before the fault starts.
* * *

## Faults that need more permissionsDirect link to heading(faults-that-need-more-permissions)

The following faults need a cluster-scoped install, a rule beyond the core permissions, or both. A namespace-scoped install binds the role with a `RoleBinding`, so it cannot grant access to cluster-scoped resources such as nodes.

Fault

Scope

Permissions beyond the core rules

[Node drain](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-drain.md)

Cluster

`nodes` \(`""`\): `patch`, `update` to cordon and uncordon the node. `pods/eviction` \(`policy`\): `create` to evict its pods.

[Node taint](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-taint.md)

`nodes` \(`""`\): `patch`, `update` to add and remove the taint. `pods/eviction` \(`policy`\): `create` for `NoExecute` taints.

[Node CPU hog](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-cpu-hog.md), [Node memory hog](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-memory-hog.md), [Node IO stress](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-io-stress.md)

`nodes` \(`""`\): `get`, `list`, which the cluster-scoped manifest already includes.

[Node network latency](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-network-latency.md), [Node network loss](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-network-loss.md)

[Node restart](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/node-restart.md), [Kubelet service kill](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/node/kubelet-service-kill.md)

`nodes` \(`""`\): `get`, `list`, which the cluster-scoped manifest already includes. Node restart also needs SSH access to the node, configured on the fault.

[Kubelet density](../../../../resilience-testing/chaos-testing/chaos-faults/kube-resilience/kubelet-density.md)

`nodes` \(`""`\): `get`, `list`, which the cluster-scoped manifest already includes. Creating pods in a `TARGET_NAMESPACE` other than the chaos runner namespace needs the core `pods` rules in that namespace.

[Pod network partition](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-network-partition.md)

`networkpolicies` \(`networking.k8s.io`\): `create`, `delete`, `get`, `list`, which the cluster-scoped manifest already includes.

[Pod autoscaler](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod/pod-autoscaler.md)

Namespace or cluster

`deployments`, `statefulsets` \(`apps`\): `update` to change the replica count, which the cluster-scoped manifest already includes.

The Node drain and Node taint rules are not part of the least-privilege `ClusterRole` on the Cluster permissions page. Add them to that `ClusterRole` before you run either fault:
* * *

## Container privilegesDirect link to heading(container-privileges)

Faults that act inside a target container's network, process, or mount namespace run their helper pod with elevated privileges: root, the container runtime socket mounted, `hostPID`, privilege escalation, and Linux capabilities such as `NET_ADMIN` and `SYS_ADMIN`. Faults that only call the Kubernetes API need none of these.

Faults

Runs as root

Privileged helper pod

Pod delete, Pod autoscaler, Pod network partition, Node drain, Node taint, Redis faults, Pod application function faults

No

Container kill, Disk fill, FS fill, Node restart

Yes

Pod CPU hog, Pod memory hog, Pod IO stress, Pod network faults \(latency, loss, corruption, duplication, rate limit\)

Pod HTTP faults, Pod API faults, Pod DNS error, Pod DNS spoof, Pod IO faults \(latency, error, mistake, attribute override\), Time chaos

Pod JVM faults

Node CPU hog, Node memory hog, Node IO stress, Node network latency, Node network loss, Kubelet service kill

[BYOC injector](../../../../resilience-testing/chaos-testing/chaos-faults/custom-faults/byoc-injector.md)

Only if you set it

If your cluster enforces Pod Security Admission, Pod Security Policies, Kyverno, or OpenShift Security Context Constraints, allow these privileges for the helper pods in the chaos runner namespace. Go to [Security templates](../../../../resilience-testing/security/security-templates.md) for ready-made policies.
* * *

## Cloud faults that run on a Kubernetes infrastructureDirect link to heading(cloud-faults-that-run-on-a-kubernetes-infrastructure)

AWS, Azure, GCP, and VMware faults also run on a Kubernetes chaos infrastructure, but they act on cloud APIs rather than on cluster resources. The faults need only the core permissions on the cluster, plus credentials for the cloud account. Each platform's permissions and authentication pages describe the cloud side.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

A node fault fails with a forbidden error on nodes

The failure occurs because the chaos service account is bound with a `RoleBinding`, which cannot grant access to nodes, or its `ClusterRole` lacks `patch` and `update` on `nodes`. Bind the `ClusterRole` with a `ClusterRoleBinding`, and add the for Node drain and Node taint.

Node drain fails with "cannot create resource pods/eviction"

The failure occurs because the `ClusterRole` has no rule for `pods/eviction` in the `policy` API group. Add the rule from , then run the experiment again.

A network or stress fault is rejected by the admission controller

The failure occurs because the helper pod requests root, `hostPID`, or Linux capabilities that a Pod Security Admission level or policy engine blocks. Allow those privileges in the chaos runner namespace, or apply one of the [security templates](../../../../resilience-testing/security/security-templates.md). The table lists which faults need them.

A fault works in one namespace but fails with a forbidden error in another

A namespace-scoped install grants permissions only in the namespaces where the role is bound. Bind the role in each target namespace, or install the infrastructure in cluster scope. Faults marked **Cluster** above always need a cluster-scoped install.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Cluster permissions](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/permissions.md) to apply the RBAC manifests to your cluster.
- Go to [Kubernetes](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes.md) to choose a fault.

| [Previous Kubernetes](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes.md) | [Next Pod](../../../../resilience-testing/chaos-testing/chaos-faults/kubernetes/pod.md) |

Last updated 12 days ago

Was this helpful?
node-fault-rules.yaml

```
- apiGroups: [""]
 resources: [nodes]
 verbs: [get, list, watch, patch, update]
- apiGroups: [policy]
 resources: [pods/eviction]
 verbs: [create]
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page details the RBAC rules and container privileges that Kubernetes faults need. Kubernetes faults run under the chaos service account that the chaos runner uses against the target cluster. The default install grants that service account `cluster-admin`, which covers every fault listed here. Review the permissions when you install with the least-privilege manifests instead.

Go to [Cluster permissions](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/permissions.md) for the complete `ClusterRole` and `Role` manifests, and for which service account is the chaos service account in each install topology.