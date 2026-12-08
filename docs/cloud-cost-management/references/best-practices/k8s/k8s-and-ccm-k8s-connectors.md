---
title: "k8s-and-ccm-k8s-connectors"
path: /cloud-cost-management/references/best-practices/k8s/k8s-and-ccm-k8s-connectors.md
depth: 4
in_degree: 2
out_degree: 3
images_b64: 0
---
## PermissionsDirect link to heading(permissions)

You will need access to create CACM connectors in Harness. When running the Terraform code, two variables need to be defined:

`HARNESS_ACCOUNT_ID` = \(Your Harness Account ID\)

`HARNESS_PLATFORM_API_KEY` = Created via a [service account](../../../../harness-platform/use-harness-platform/platform-access-control/add-and-manage-service-account.md) with connector and CACM admin permissions across all resources.

## Setup providersDirect link to heading(setup-providers)

We need to leverage the Harness Terraform provider. We will use this provider to create two connectors for each cluster. We will also define all of our cluster names within Terraform `locals` block. The cluster names will be used to create the connectors.

```
terraform {
 required_providers {
  harness = {
   source = "harness/harness"
  }
 }
}

provider "harness" {}

locals {
  cluster_names = toset(["cluster-a", "cluster-b", "cluster-c"])
}
```
## Create a K8s connector for each clusterDirect link to heading(create-a-k8s-connector-for-each-cluster)

This is the first connector we need to provision. It addresses the question: "How do I connect to the delegate in the cluster"?

## Create a CACM K8s connector for each clusterDirect link to heading(create-a-cacm-k8s-connector-for-each-cluster)

This connector can only be provisioned after the K8s connector. It is in charge of letting the process know we need to start gathering metrics for CACM.

## ConclusionDirect link to heading(conclusion)

This is a general example of taking a list of clusters and creating the two necessary connectors to get K8s costs into CACM. Before you create these connectors, you need to be sure you have a delegate running in the cluster. If the EKS clusters are running in AWS, the metrics server also needs to be enabled in each cluster.

| [Previous IaC for a CACM Only Delegate](../../../../cloud-cost-management/references/best-practices/k8s/ccm-only-delegate.md) | [Next Onboarding](../../../../cloud-cost-management/references/onboarding.md) |

Last updated 18 days ago

Was this helpful?
```
resource "harness_platform_connector_kubernetes" "cluster-connector" {
 for_each = local.cluster_names
 identifier = replace(each.value, "-", "_")
 name    = replace(each.value, "_", "-")

 inherit_from_delegate {
  delegate_selectors = [each.value]
 }
}
```
```
resource "harness_platform_connector_kubernetes_cloud_cost" "ccm-cluster-connector" {
 for_each = local.cluster_names
 identifier = "${replace(each.value, "-", "_")}_ccm"
 name    = "${replace(each.value, "_", "-")}-ccm"

 features_enabled = ["VISIBILITY", "OPTIMIZATION"]
 connector_ref  = harness_platform_connector_kubernetes.cluster-connector[each.key].id
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The process below defines how to provision Harness connectors to get K8s costs into CACM.