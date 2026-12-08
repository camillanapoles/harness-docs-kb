---
title: "Required"
path: /cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/enablement-methods/installation-guide.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
# Required
export CLUSTER_NAME="your-cluster-name"
export REGION="us-west-2"
export CCM_K8S_CONNECTOR_ID="your_connector_id"
export TOKEN="your-harness-api-token"

# Optional
export INSTALL_NAMESPACE="kube-system"
export VPA_ENABLED=false
export CLUSTER_ORCH_CHANNEL="stable"
```
```php
# Update kubeconfig for your EKS cluster
aws eks update-kubeconfig --name $CLUSTER_NAME --region $REGION

# Verify connection
kubectl cluster-info
kubectl get nodes
```
```bash
curl -fsSL https://app.harness.io/gateway/ccm/api/cluster-orchestrator/enable-script?accountIdentifier=YOUR_ACCOUNT_ID | bash
```
```bash
# Check Cluster Orchestrator pods
kubectl get pods -n $INSTALL_NAMESPACE | grep -E "cluster-orch|harness"

# Check Helm release (if installed via Helm)
helm list -n $INSTALL_NAMESPACE

# Verify in Harness UI
# Navigate to Cloud Costs > Cluster Orchestrator
# Your cluster should show "Connected" status
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers the installation and setup of Harness Cluster Orchestrator for AWS EKS clusters using the enablement script.

## PrerequisitesDirect link to heading(prerequisites)

### Required toolsDirect link to heading(required-tools)

Tool

Minimum Version

Purpose

**AWS CLI**

2.15.10

AWS service interaction and IAM configuration

**Helm**

v3.x

Kubernetes package management \(recommended\)

**kubectl**

1.20\+

Kubernetes cluster management

### AWS permissionsDirect link to heading(aws-permissions)

Your AWS credentials must have permissions for:
- **EKS**: Describe clusters, update cluster configuration
- **IAM**: Create/update roles, policies, and instance profiles
- **EC2**: Create/modify tags, describe instances and security groups
- **STS**: Assume roles for OIDC provider integration

### Kubernetes permissionsDirect link to heading(kubernetes-permissions)

Your kubectl context must have cluster-admin permissions or equivalent to:
- Create namespaces, deployments, and services
- Create and modify CRDs \(Custom Resource Definitions\)
- Create service accounts and RBAC resources
- Install Helm charts

### Harness prerequisitesDirect link to heading(harness-prerequisites)
1. **Active Harness Account** with CACM module enabled
2. **Kubernetes Connector** configured for your cluster
3. **API Token** with CACM permissions
* * *

## Environment variablesDirect link to heading(environment-variables)

### Required variablesDirect link to heading(required-variables)

Variable

Description

Example

`CLUSTER_NAME`

EKS cluster name as it appears in AWS

`production-eks-cluster`

`REGION`

AWS region where your cluster is deployed

`us-west-2`

`CCM_K8S_CONNECTOR_ID`

Harness CACM Kubernetes connector ID

`prod_eks_connector`

`TOKEN`

Harness API token for authentication

`sat.myaccount.abc123...`
* * *

## Installation methodsDirect link to heading(installation-methods)
- [Link to Operator](https://hub.docker.com/r/harness/cluster-orchestrator/tags)
- [Link to Helm Chart](https://app.harness.io/ng/account/6NTMT--yR7ORXKPqwLDioA/module/code/repos/Helm)

### Helm installationDirect link to heading(helm-installation)

Helm provides:
- **Lifecycle Management** - Upgrades, rollbacks, and uninstallation
- **Configuration Management** - Centralized values.yaml for all settings
- **Version Control** - Track installed versions and changes
- **Atomic Operations** - All-or-nothing deployments with automatic rollback

To see detailed instructions for Helm installation, refer to the [Helm Installation Guide](../../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/enablement-methods/setting-up-co-helm.md).

### kubectl installationDirect link to heading(kubectl-installation)

Direct kubectl installation using YAML manifests is supported for backward compatibility.

To see detailed instructions for kubectl installation, refer to the [kubectl Installation Guide](../../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/enablement-methods/kubectl.md).

### Migration from kubectl to HelmDirect link to heading(migration-from-kubectl-to-helm)

If you have an existing kubectl-based installation, the script provides automated migration:
1. **Run the enablement script** as you normally would
2. **Script detects** existing kubectl-managed deployments
3. **Prompt appears:**
4. **Enter**`y` to proceed with migration

The script will:
- Scale down existing deployments to 0 replicas
- Delete old kubectl-managed resources
- Label existing CRDs for Helm adoption
- Install fresh via Helm with same configuration

> **Expected Downtime:** 1-2 minutes during migration
* * *

## Autoscaler managementDirect link to heading(autoscaler-management)

Cluster Orchestrator replaces traditional Kubernetes autoscalers. The script automatically detects and manages existing autoscalers.

### Automatic detectionDirect link to heading(automatic-detection)

The script checks for existing autoscalers in:
- **Karpenter**: `karpenter-system` and `kube-system` namespaces
- **Cluster Autoscaler**: `kube-system` namespace
- **Custom locations**: Interactive mode allows specifying custom namespaces

### Scale-Down processDirect link to heading(scale-down-process)

**Interactive Mode:**
1. Script displays detected autoscaler details
2. Prompts for confirmation to scale down
3. Scales deployment to 0 replicas \(does not delete\)
4. Continues with installation

**Non-Interactive Mode \(**`AUTO_APPROVE=true`**\):**
- Automatically scales down detected autoscalers
- No user confirmation required
- All actions logged for audit trail

### Legacy Karpenter detectionDirect link to heading(legacy-karpenter-detection)

If legacy Karpenter v1alpha5 provisioners are detected, the script will:
1. Display a warning message
2. Exit with instructions to upgrade Karpenter first
3. Provide a link to the [Karpenter upgrade guide](https://karpenter.sh/docs/upgrading/upgrade-guide/)

> **Note:** You must upgrade to Karpenter v1beta1 or later before enabling Cluster Orchestrator.
* * *

## Installation stepsDirect link to heading(installation-steps)

### Step 1: Set environment variablesDirect link to heading(step-1-set-environment-variables)

### Step 2: Configure kubectl contextDirect link to heading(step-2-configure-kubectl-context)

### Step 3: Run the enablement scriptDirect link to heading(step-3-run-the-enablement-script)

Get the enablement script from the Harness UI:
1. Navigate to **Cloud Costs > Cluster Orchestrator**
2. Click **Enable Cluster Orchestrator**
3. Select your cluster and click **Generate Script**
4. Run the generated command

### Step 4: Verify installationDirect link to heading(step-4-verify-installation)
* * *

| [Previous Enabling Cluster Orchestrator](../../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/enablement-methods.md) | [Next Disable/Delete Cluster Orchestrator](../../../../cloud-cost-management/cost-optimization/cluster-orchestrator-for-aws-eks-clusters/enablement-methods/delete.md) |

Last updated 1 month ago

Was this helpful?
```
Legacy kubectl deployment detected.
Migrate to Helm? (upgrades, rollbacks, history - ~1-2 min downtime)
Migrate to Helm? (y/n):
```
```