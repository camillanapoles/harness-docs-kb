---
title: "co-exist-with-karpenter"
path: /cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/co-exist-with-karpenter.md
depth: 3
in_degree: 3
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- **How it works:** How Cluster Orchestrator runs alongside Karpenter and keeps your Karpenter in charge of scaling nodes.
- **What you get:** Which Cluster Orchestrator features work as usual, which ones are limited, and which ones you cannot use while Karpenter is in charge.
- **How to turn it on:** How to enable Co-exist with Karpenter with a single flag, without any extra AWS permissions.
- **When you are ready for more:** How to move to full Cluster Orchestrator and let Harness handle scaling.
* * *

## Before you beginDirect link to heading(before-you-begin)

Make sure you have the following before you enable **Co-exist with Karpenter**:
- **A working Karpenter setup:** Karpenter is already installed on your EKS cluster and provisioning nodes. **Co-exist with Karpenter** adds to this setup, it does not replace it.
- **A connected cluster:** Your EKS cluster is connected to Harness. Go to [Harness Kubernetes connector](../../../harness-platform/use-harness-platform/connectors/cloud-providers/add-a-kubernetes-cluster-connector.md) to set one up.
- **The base requirements:** You meet the standard Cluster Orchestrator prerequisites. Go to [Get Started](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/getting-started.md) to review them.
* * *

## How co-exist with Karpenter worksDirect link to heading(how-co-exist-with-karpenter-works)

Cluster Orchestrator runs as a set of workloads inside your cluster. Each workload handles one job, such as scaling nodes, distributing pods, or collecting telemetry.

Cluster Orchestrator supports two types of installation: **Default Installation** and **Co-exist with Karpenter**. They differ in which workloads are installed and in whether Cluster Orchestrator or your existing Karpenter scales your nodes.

Workload

Resource name

Description

Default Installation

Co-exist with Karpenter

**Operator**

`cluster-orch-operator`

The main controller that runs Cluster Orchestrator inside your cluster

✅

✅

**Distributor**

`cluster-orch-distributor`

Places your workloads across nodes

✅

✅

**Telemetry Collector**

`cluster-telemetry-collector`

Sends cluster cost and usage data to Harness

✅

✅

**Interrupt Listener**

`cluster-orch-interrupt-listener`

Watches for spot interruptions

✅

✅

**Autoscaler**

`cluster-orch-autoscaler`

Provisions and scales your nodes

✅

❌

### Default installationDirect link to heading(default-installation)

The **Default Installation** installs all five workloads. The **Autoscaler** provisions and scales your nodes, so you scale down your existing Karpenter and **Cluster Orchestrator** manages the cluster on its own. Go to the [Installation Guide](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/enablement-methods/installation-guide.md) to set up the Default Installation.

### Co-exist with KarpenterDirect link to heading(co-exist-with-karpenter-mode)

**Co-exist with Karpenter** installs the same workloads except the **Autoscaler**. Your existing Karpenter keeps provisioning and scaling nodes, and the other four workloads run alongside it. Because you keep Karpenter in charge, this installation skips the AWS cloud setup and needs no extra AWS permissions.

Because your existing Karpenter setup provisions and scales the nodes, Cluster Orchestrator does not control every action in the cluster. Cluster Orchestrator features therefore fall into three levels of support:
- **Fully supported:** The feature works the same as in the **Default Installation**.
- **Degraded:** The feature works, but with reduced capability, because Karpenter controls node provisioning.
- **Not supported:** The feature is not available, because it requires Cluster Orchestrator to control node provisioning.

Go to to review the support level for each feature.
* * *

## Feature support in co-exist with KarpenterDirect link to heading(feature-support-in-co-exist-with-karpenter)

The following table shows how each Cluster Orchestrator feature behaves when you run Cluster Orchestrator alongside your existing Karpenter.

Feature

Support level

Telemetry collection

Fully supported

Collects the same cost and usage data as the **Default Installation**

Workload distribution

Degraded

Pod-level distribution works, but provisioning-time distribution does not, because Cluster Orchestrator does not control node provisioning

Cluster schedules

Karpenter removes idle nodes as your workloads scale down

VPA

Karpenter provisions nodes sized to fit the pod resource requests that VPA sets

NodePools and NodeClass UI

The UI is likely empty because the NodePool sync runs in the autoscaler, which is not installed in this mode

Bin packing

Karpenter's built-in consolidation is not the same as Cluster Orchestrator's bin packing feature; the Harness pod evictor requires the autoscaler for NodePool configuration

Spot orchestration

Not supported

The interrupt listener, cordon, provision, and drain logic all run inside the autoscaler pod, which is not installed in this mode

Spot-to-spot consolidation

Only applied through the Harness autoscaler's Karpenter integration, which is not installed in this mode

Commitment integration

Not available, because Karpenter decides when to use committed capacity, not Cluster Orchestrator

Fallback and reverse fallback

Not available, because Cluster Orchestrator does not control which instances are provisioned

Replacement schedules

Not available, because Cluster Orchestrator does not replace nodes in this installation

Distribution strategy

Not available, because Cluster Orchestrator does not control how instances are selected
* * *

## Enable co-exist with KarpenterDirect link to heading(enable-co-exist-with-karpenter)

Enable Co-exist with Karpenter by running the Cluster Orchestrator enablement script with the autoscaler disabled. The script installs the Cluster Orchestrator add-ons without the autoscaler and without any AWS cloud setup, so no additional AWS permissions are required.

The `AUTOSCALER_ENABLED` flag is only available on the AWS enablement script.
1. Log in to [Harness](https://app.harness.io/) and go to **Cloud Costs** > **Cluster Orchestrator**.
2. Select your cluster, then open the configuration screen.
3. Copy the generated enablement script.
4. Add `AUTOSCALER_ENABLED=false` manually at the start of the copied command, then run it.
The Harness UI does not add this flag for you. Copy the generated command and add `AUTOSCALER_ENABLED=false` at the start before running it.
With `AUTOSCALER_ENABLED=false`, the script skips the autoscaler workload and the AWS cloud setup, and installs only the Kubernetes workloads that run alongside Karpenter.
For example, the generated command looks similar to the following, with `AUTOSCALER_ENABLED=false` added at the start:
VPA is disabled by default. To use VPA in Co-exist with Karpenter, add `VPA_ENABLED=true` to the command.
5. Verify the installation. In Co-exist with Karpenter, the four Cluster Orchestrator workloads run and the `cluster-orch-autoscaler` deployment is absent:
Confirm the `cluster-orch-operator`, `cluster-orch-distributor`, and `cluster-telemetry-collector` deployments and the `cluster-orch-interrupt-listener` DaemonSet are present, and that `cluster-orch-autoscaler` is not.
* * *

## Migrate to full Cluster OrchestratorDirect link to heading(migrate-to-full-cluster-orchestrator)

When you are ready to let Harness manage node provisioning, migrate from Co-exist with Karpenter to the full installation:
1. Scale down your Karpenter deployment.
2. Re-run the enablement script with the autoscaler enabled.

After migration, the degraded and unsupported features become fully available, and Cluster Orchestrator manages all node scaling. Go to the [Installation Guide](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/enablement-methods/installation-guide.md) to review the full installation.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

The NodePools and NodeClass UI is empty after installing Co-exist with Karpenter.

**Expected behaviour.** NodePool sync runs inside the autoscaler, which is not installed in Co-exist with Karpenter. The UI populates only after you migrate to the full installation.

The interrupt listener is reporting errors in Co-exist with Karpenter.

**Expected behaviour.** The interrupt listener is installed but the spot handling logic \(cordon, provision, drain\) runs inside the autoscaler pod, which is not installed in this mode. Interrupt listener errors in co-exist mode do not affect your cluster. Migrate to the full installation to enable full spot orchestration.

A feature such as bin packing or workload distribution is enabled in the Harness UI but has no effect.

Several Cluster Orchestrator features depend on the autoscaler that is not installed in Co-exist with Karpenter. Enabling these features in the UI has no effect in this mode. Go to to review which features are available, and migrate to the full installation to use autoscaler-dependent features.

A Cluster Orchestrator feature such as commitment integration or reverse fallback has no effect in Co-exist with Karpenter.

The Cluster Orchestrator features are not supported in Co-exist with Karpenter because they require Cluster Orchestrator to control node provisioning. Migrate to the full installation to use them.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Cluster Orchestrator vs Karpenter](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/cluster-vs-karpenter.md) to compare the two approaches.
- Go to [Features of Cluster Orchestrator](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/feature-of-co.md) to configure the add-ons.

| [Previous Cluster Orchestrator vs Karpenter](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/cluster-vs-karpenter.md) | [Next How it works: Cluster Orchestrator for AWS EKS](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/working.md) |

Last updated 7 days ago

Was this helpful?
```
AUTOSCALER_ENABLED=false <generated enablement script>
```
```bash
AUTOSCALER_ENABLED=false \

 CCM_K8S_CONNECTOR_ID=my_eks_connector \

 TOKEN=<harness_api_token> \

 CLUSTER_NAME="my-eks-cluster" \

 REGION=us-east-2 \

 VPA_ENABLED=false \

 /bin/bash -c "$(curl -H 'x-api-key: <harness_api_token>' -fsSL 'https://app.harness.io/lw/api/accounts/<account_id>/clusters/orchestrator/onboard?accountIdentifier=<account_id>')"
```
```bash
kubectl get deploy,daemonset -A | grep "cluster-orch\|cluster-telemetry"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**Co-exist with Karpenter** enables you to run Cluster Orchestrator alongside your existing AWS Karpenter installation instead of replacing it. You keep Karpenter in charge of node provisioning and scaling, and you add only the Cluster Orchestrator capabilities you want, such as telemetry, workload distribution, and cluster schedules. Installation requires no additional AWS permissions, and you can remove the add-ons at any time with no impact on your Karpenter setup.