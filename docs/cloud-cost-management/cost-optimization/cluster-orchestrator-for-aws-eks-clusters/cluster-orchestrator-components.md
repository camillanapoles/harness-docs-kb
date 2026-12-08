---
title: "cluster-orchestrator-components"
path: /cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/cluster-orchestrator-components.md
depth: 3
in_degree: 1
out_degree: 3
images_b64: 0
---
### RolesDirect link to heading(roles)

#### AWSDirect link to heading(aws)

Resource

Name

Description

**IAM Role**

`harness-ccm-<cluster>-node`

IAM role for EKS worker nodes with CCM-required policies

**Access Entry**
Newer EKS "Access Entries" system to bind IAM role into Kubernetes \(system:nodes\)

**Instance Profile**

`harness-ccm-<cluster>-inst-prof`

Allows EC2 nodes to assume the node IAM role

**OIDC Provider**
Enables IRSA \(IAM Roles for Service Accounts\) for secure AWS IAM usage

**IAM Policy Update**
Adds extra describe/EC2 permissions required for CCM

**Resource Tagging**

`harness.io/<cluster>`

Marks infrastructure \(SGs, Subnets, AMIs\) for CCM resource discovery

#### HarnessDirect link to heading(harness)

**Service Account**
Created via API to represent the cluster orchestrator

**API Key \+ Token**
Issued and stored in K8s as a secret for cluster-to-Harness communication

**Cluster Registration**
Registers your EKS cluster with Harness CACM

### ComponentsDirect link to heading(components)

#### Core resourcesDirect link to heading(core-resources)

Resource Type

**Namespace**

`kube-system`

Default namespace where CCM orchestrator is installed

**Secret**

`harness-api-key`

Stores Harness API token for cluster components

#### Cluster Orchestrator componentsDirect link to heading(cluster-orchestrator-components)

Component Type

**Deployment**

`cluster-orch-operator` \(harness-ccm\)

Main controller managing CCM orchestration inside cluster. Limits: CPU: 1, Memory: 1Gi

`cluster-orch-distributor` \(kube-system\)

Manages workload distribution across nodes. Limits: CPU: 500m, Memory: 512Mi

`cluster-telemetry-collector` \(kube-system\)

Collects cluster cost/usage data and sends it to Harness. Limits: CPU: 1, Memory: 1Gi

`cluster-orch-autoscaler` \(kube-system\)

Provisions and scales nodes by encapsulating Karpenter functionality. Skipped in [Co-exist with Karpenter](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/co-exist-with-karpenter.md). Limits: CPU: 1, Memory: 1Gi

**Service**

`cluster-orch-operator`

Cluster Orchestrator operator service

**DaemonSet**

`cluster-orch-interrupt-listener`

Listens for spot preemption events and reports to Harness

#### Service accounts & RBACDirect link to heading(service-accounts-and-rbac)

Each of these components gets a ServiceAccount, ClusterRole, and ClusterRoleBinding:

Purpose

`ccm-cluster-orchestrator-operator`

Permissions for the orchestrator operator deployment

`ccm-cluster-orchestrator-distributor`

Permissions for the workload distributor deployment

`ccm-cluster-orchestrator-metrics`

Handles metrics collection for observability

`ccm-cluster-orchestrator-interruption`

Manages pod eviction/node interruption handling

`ccm-cluster-orchestrator-autoscaler`

Permissions for the autoscaler deployment that provisions and scales nodes

#### Custom resource definitions \(CRDs\)Direct link to heading(custom-resource-definitions-crds)

CRD Name

`nodepools.karpenter.sh`

Defines node pools for Karpenter provisioning

`nodeclaims.karpenter.sh`

Manages node claims for Karpenter

`ec2nodeclasses.karpenter.k8s.aws`

Defines EC2 node class templates for Karpenter provisioning

`workloaddistributionrules.ccm.harness.io`

Harness CACM custom CRD to control workload placement and distribution

| [Previous Features of Cluster Orchestrator](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/feature-of-co.md) | [Next Cluster Orchestrator vs Karpenter](../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/cluster-vs-karpenter.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Cluster Orchestrator deploys several Kubernetes resources to manage and optimize your cluster infrastructure. This document provides a comprehensive overview of all components installed during deployment.

Cluster Orchestrator installation creates a comprehensive set of infrastructure components across both AWS and Kubernetes environments: