---
title: "troubleshooting"
path: /cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/troubleshooting.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
## DaemonSet pods not scheduling on Harness-managed nodesDirect link to heading(daemonset-pods-not-scheduling-on-harness-managed-nodes)

Cluster Orchestrator does not automatically manage DaemonSet scheduling. You must add tolerations to your DaemonSets manually.

### Option 1: Run DaemonSet on ALL nodesDirect link to heading(option-1-run-daemonset-on-all-nodes)

If you want your DaemonSet to run on every node in the cluster \(including Harness-managed nodes\), add a universal toleration:

```csharp
apiVersion: apps/v1
kind: DaemonSet
metadata:
 name: my-daemonset
 namespace: my-namespace
spec:
 selector:
  matchLabels:
   app: my-daemonset
 template:
  metadata:
   labels:
    app: my-daemonset
  spec:
   tolerations:
    - operator: Exists
   containers:
    - name: my-container
     image: my-image:latest
```
The \`operator: Exists\` toleration matches any taint, ensuring the DaemonSet runs on all nodes regardless of taints.

### Option 2: Run DaemonSet ONLY on Harness-managed nodesDirect link to heading(option-2-run-daemonset-only-on-harness-managed-nodes)

If you want your DaemonSet to run exclusively on Harness-managed nodes, add a specific toleration:

This toleration only matches the Harness taint, so the DaemonSet will only schedule on nodes with this specific taint.

### Option 3: Run DaemonSet on specific node typesDirect link to heading(option-3-run-daemonset-on-specific-node-types)

If you want your DaemonSet to run only on specific Harness-managed node types, use tolerations with explicit values:

**Spot Nodes Only**

**On-Demand Nodes Only**

**Both Spot and On-Demand \(exclude Disabled\)**

| [Previous Release Notes](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/release-notes.md) | [Next Budgets](../../../cloud-cost-management/cost-governance/budgets.md) |

Last updated 2 months ago

Was this helpful?
```csharp
apiVersion: apps/v1
kind: DaemonSet
metadata:
 name: my-daemonset
 namespace: my-namespace
spec:
 selector:
  matchLabels:
   app: my-daemonset
 template:
  metadata:
   labels:
    app: my-daemonset
  spec:
   tolerations:
    - key: ccm.harness.io/spot-ready
     operator: Exists
     effect: NoSchedule
   containers:
    - name: my-container
     image: my-image:latest
```
```
tolerations:
 - key: ccm.harness.io/spot-ready
  operator: Equal
  value: Ready
  effect: NoSchedule
```
```
tolerations:
 - key: ccm.harness.io/spot-ready
  operator: Equal
  value: NotReady
  effect: NoSchedule
```
```
tolerations:
 - key: ccm.harness.io/spot-ready
  operator: Equal
  value: Ready
  effect: NoSchedule
 - key: ccm.harness.io/spot-ready
  operator: Equal
  value: NotReady
  effect: NoSchedule
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.