---
title: "Source: gitops-helm/charts/argo-cd/templates/argocd-application-controller/serviceaccount.yaml"
path: /continuous-delivery/use-gitops/gitops-entities/clusters/create-cluster-with-azure-wif.md
depth: 4
in_degree: 2
out_degree: 3
images_b64: 0
---
# Source: gitops-helm/charts/argo-cd/templates/argocd-application-controller/serviceaccount.yaml
apiVersion: v1
kind: ServiceAccount
automountServiceAccountToken: true
metadata:
annotations:
azure.workload.identity/client-id: your-client-id
azure.workload.identity/tenant-id: your-tenant-id
name: argocd-application-controller
namespace: argocd
labels:
# ... existing labels
```
```
# Source: gitops-helm/charts/argo-cd/templates/argocd-repo-server/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
name: argocd-repo-server
namespace: argocd
# ... other metadata
spec:
template:
metadata:
annotations:
# ... existing annotations
labels:
azure.workload.identity/use: "true"
# ... existing labels
```
```bash
az identity federated-credential create \

--name "harness-gitops-federated-credential" \

--identity-name "$IDENTITY_NAME" \

--resource-group "$RESOURCE_GROUP" \

--issuer "$OIDC_ISSUER_URL" \

--subject "system:serviceaccount:argocd:argocd-application-controller"
```
```bash
kubectl apply -f gitops-agent.yaml
```
```bash
kubectl get pods -n argocd
```
```bash
CLUSTER_ENDPOINT=$(az aks show -g "$RESOURCE_GROUP" -n "$CLUSTER_NAME" --query fqdn -o tsv)
echo "Cluster endpoint: https://$CLUSTER_ENDPOINT"

CA_CERT=$(az aks get-credentials -g "$RESOURCE_GROUP" -n "$CLUSTER_NAME" --file - | grep certificate-authority-data | awk '{print $2}')
echo "CA Certificate: $CA_CERT"
```
```
apiVersion: v1
kind: Secret
metadata:
name: gitops-cluster-secret
namespace: argocd
labels:
argocd.argoproj.io/secret-type: cluster
type: Opaque
stringData:
name: azure-wif-cluster
server: https://your-cluster-endpoint
config: |
{
"execProviderConfig": {
"command": "argocd-k8s-auth",
"env": {
"AAD_ENVIRONMENT_NAME": "AzurePublicCloud",
"AZURE_CLIENT_ID": "your-client-id",
"AAD_LOGIN_METHOD": "workloadidentity"
},
"args": ["azure"],
"apiVersion": "client.authentication.k8s.io/v1beta1"
},
"tlsClientConfig": {
"insecure": false,
"caData": "your-base64-encoded-ca-cert"
}
}
```
```bash
kubectl apply -f cluster-secret.yaml
```
```bash
kubectl get secret gitops-cluster-secret -n argocd -o yaml
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In this guide, you will set up Harness GitOps \(powered by Argo CD\) to connect securely to an Azure Kubernetes Service \(AKS\) cluster without storing kubeconfigs or static credentials.

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- What is and how it enables keyless authentication for AKS clusters.
- The for connecting an AKS cluster to Harness GitOps.
- How to configure AKS security, enable OIDC and workload identity, and create federated credentials for the GitOps agent.
- How to a cluster that does not appear healthy after setup.

## Before you beginDirect link to heading(before-you-begin)

Before setting up Azure WIF with GitOps, ensure you have:
- **Azure subscription** with appropriate permissions to:
 - Create and manage Azure AD applications
 - Create and manage Managed Identities
 - Assign RBAC roles
 - Manage AKS clusters
- **AKS cluster** with specific authentication and authorization configuration
- **Harness GitOps module** enabled in your account

**Authentication and authorization requirements**

Your AKS cluster must be configured with one of these specific authentication and authorization combinations:
- **Microsoft Entra ID authentication with Azure RBAC**, OR
- **Microsoft Entra ID authentication with Kubernetes RBAC**

Other authentication methods may cause connection failures.

## What is Azure WIFDirect link to heading(what-is-azure-wif)

Azure **Workload Identity Federation \(WIF\)** allows Kubernetes ServiceAccounts to securely access Azure resources **without storing credentials or secrets** in the cluster.
Instead, AKS issues short-lived tokens through its **OpenID Connect \(OIDC\) issuer**, which Azure validates before granting access to the linked Azure AD application.

With WIF:
- No kubeconfigs or static service principal secrets are stored
- Authentication is short-lived and automatically rotated
- Access is scoped to a specific Kubernetes ServiceAccount

Go to the [Azure Workload Identity Federation documentation](https://learn.microsoft.com/en-us/azure/aks/workload-identity-overview) to learn more about how WIF works in AKS.

## Overview of the setup processDirect link to heading(overview-of-the-setup-process)

The Azure WIF setup involves these key steps:
1. **Configure AKS security**: Set up proper authentication and authorization.
2. **Enable OIDC and workload identity**: Enable your AKS cluster to issue trusted tokens.
3. **Create managed identity**: Create an Azure managed identity for your GitOps agent.
4. **Download and modify GitOps agent YAML**: Download the agent YAML and add workload identity annotations.
5. **Configure federated credentials**: Link your Kubernetes ServiceAccount to the managed identity.
6. **Deploy GitOps agent**: Install the modified agent.
7. **Create cluster secret**: Configure the cluster connection with workload identity authentication.
8. **Verify setup**: Ensure the cluster appears healthy in the Harness UI.

## Configure AKS security settingsDirect link to heading(configure-aks-security-settings)

Ensure your AKS cluster is configured with the correct authentication and authorization method. Your cluster must use one of these configurations.

**Option 1: Microsoft Entra ID authentication with Azure RBAC**

**Option 2: Microsoft Entra ID authentication with Kubernetes RBAC**

**Using the Azure portal**
1. Go to the [Azure portal](https://portal.azure.com/) to sign in to your Azure account.
2. Go to **Kubernetes services** and select your AKS cluster.
3. In the left menu, click **Authentication and authorization**.
4. Under **Authentication method**, select **Microsoft Entra ID**.
5. Under **Authorization**, choose either:
  - **Azure RBAC** \(recommended for most scenarios\)
  - **Kubernetes RBAC** \(if you prefer Kubernetes-native RBAC\)
6. Click **Save** to apply the changes.

## Enable OIDC provider and workload identityDirect link to heading(enable-oidc-provider-and-workload-identity)

Enable the OIDC issuer and workload identity on your AKS cluster.

**Using the Azure CLI**
1. In your AKS cluster page, go to **Settings** -> **Security**.
2. Under **Workload Identity**, toggle **Enable workload identity** to **Enabled**.
3. Under **OIDC Issuer**, toggle **Enable OIDC issuer** to **Enabled**.
4. Click **Save** to apply the changes.
5. After saving, note down the **OIDC Issuer URL** displayed. You need this for federated credentials.

**Retrieve the OIDC issuer URL**

Get the OIDC issuer URL, which you need for configuring federated credentials.
1. In your AKS cluster page, go to **Settings** -> **Security**.
2. Under **OIDC Issuer**, copy the **Issuer URL** value.
3. Save this URL. You need it when configuring federated credentials.

## Create managed identityDirect link to heading(create-managed-identity)

Create an Azure managed identity that will be used by your GitOps agent.
1. In the Azure portal, search for **Managed Identities** and select it.
2. Click **\+ Create** to create a new managed identity.
3. Fill in the details:
  - **Subscription**: Select your subscription
  - **Resource group**: Select your resource group
  - **Region**: Select the same region as your AKS cluster
  - **Name**: Enter `gitops-managed-identity` \(or your preferred name\)
4. Click **Review \+ create**, then **Create**.
5. Once created, click **Go to resource**.

**Get the client ID and tenant ID**

Retrieve the client ID and tenant ID that you need for the service account annotations.

Go to [Get client ID from managed identity](https://learn.microsoft.com/en-us/azure/aks/use-managed-identity) to learn how Azure derives the client ID, and go to [Get tenant ID](https://learn.microsoft.com/en-us/azure/azure-portal/get-subscription-tenant-id) to learn how to find your tenant ID.

**Getting the client ID and tenant ID through the portal**

To get the client ID:
1. In your managed identity page, go to **Overview**.
2. Copy the **Client ID** value.
3. Save this value. You need it for service account annotations.

To get the tenant ID:
1. In the Azure portal, click your profile icon \(top right\).
2. Click **Switch directory** or go to **Microsoft Entra ID**.
3. In the **Overview** page, copy the **Tenant ID** value.
4. Alternatively, you can find it in your subscription details.

## Download and modify the GitOps agent YAMLDirect link to heading(download-and-modify-the-gitops-agent-yaml)

Before you can configure workload identity authentication, download the GitOps agent YAML from Harness and make specific modifications to it.

**Download the GitOps agent YAML from Harness**

First, download the agent YAML file from your Harness account.
1. **Log in to your Harness account** and navigate to the GitOps module.
2. Go to **GitOps** -> **Settings** -> **GitOps Agents**.
3. Click **\+ New GitOps Agent**.
4. Fill in the agent details:
  - **Name**: Enter a descriptive name for your agent \(for example, `azure-wif-agent`\)
  - **Agent Type**: Select **Argo CD**
  - **Namespace**: Enter `argocd` \(this must match the namespace in your federated credentials\)
5. Click **Continue** or **Next**.
6. **Download the agent YAML file.** This is a file named something like `gitops-agent.yaml`.
7. **Save the file locally.** You need to edit it before applying it to your cluster.

**Do not apply the YAML file until you finish the modifications**

Do not apply the agent YAML to your cluster yet. You must first modify it with the workload identity annotations as described in the next steps.

**Modify the application controller service account**

Now that you have the agent YAML file, modify it to include workload identity annotations.

Open the downloaded YAML file in your preferred text editor. Find the application controller service account section. Look for this section in the file:

**Example:**

Add the required annotations to the `metadata.annotations` section:
- `azure.workload.identity/client-id`: Replace `your-client-id` with the Client ID from the managed identity step
- `azure.workload.identity/tenant-id`: Replace `your-tenant-id` with the Tenant ID from the managed identity step

**Add the workload identity label to the repo server**

Find the repo server deployment section. Look for this section in the same YAML file:

Add the workload identity label to the `spec.template.metadata.labels` section:
- Add `azure.workload.identity/use: "true"`

This setting allows the repo server to use the workload identity.

**Verify your modifications**

Before proceeding, double-check that you made these changes:
- Added the `azure.workload.identity/client-id` annotation with your actual Client ID
- Added the `azure.workload.identity/tenant-id` annotation with your actual Tenant ID
- Added the `azure.workload.identity/use: "true"` label to the repo server deployment
- Saved the modified YAML file

**Keep a backup of the original file**

Keep the original downloaded file as a backup in case you need to start over with the modifications.

## Configure federated credentialsDirect link to heading(configure-federated-credentials)

Create federated credentials to allow the service account to use the managed identity.

**Navigate to the managed identity**
1. In the Azure portal, go to **Managed Identities**.
2. Select the identity you created earlier \(`gitops-managed-identity`\).
3. Go to **Settings** -> **Federated credentials**.
4. Click **Add credential**.

**Configure the federated credential**

Fill in the following details:
- **Federated credential scenario**: Select "Kubernetes accessing Azure resources"
- **Cluster issuer URL**: Use the OIDC issuer URL from the previous step
- **Namespace**: `argocd` \(the namespace where you are deploying your GitOps application\)
- **Service account**: `argocd-application-controller` \(must match the service account name in your agent YAML\)
- **Name**: `harness-gitops-federated-credential` \(or any descriptive name\)

Alternatively, use the Azure CLI:

## Deploy the GitOps agentDirect link to heading(deploy-the-gitops-agent)

Apply the modified GitOps agent YAML to your cluster.

**Verify agent health**

Wait for the agent to become healthy.

Check that all pods are running and the agent shows as **Healthy** in the Harness UI.

## Create cluster secretDirect link to heading(create-cluster-secret)

Create a Kubernetes secret that defines how to connect to your cluster using workload identity authentication.

**Prepare cluster information**

Get your cluster's API server endpoint and CA certificate.

**Create the secret YAML**

Create a secret YAML file with the following content.

Replace the following values:
- `your-cluster-endpoint`: Your cluster's API server endpoint
- `your-client-id`: The client ID from your managed identity
- `your-base64-encoded-ca-cert`: The base64-encoded CA certificate

**Apply the secret**

**Verify the secret**

Check that the secret was created correctly.

## Verify setup in the Harness UIDirect link to heading(verify-setup-in-the-harness-ui)

**Check cluster status**
1. Navigate to **GitOps** -> **Settings** -> **Clusters** in your Harness account.
2. You should see your cluster listed with a **Healthy** status.
3. The cluster should show as **Connected**.

## TroubleshootingDirect link to heading(troubleshooting)

If the cluster does not appear healthy:
1. **Verify agent status**: Ensure all GitOps agent pods are running.
2. **Check service account annotations**: Verify the client ID and tenant ID are correct.
3. **Validate federated credentials**: Ensure the issuer URL and subject match your configuration.
4. **Review secret configuration**: Check that the cluster secret has the correct endpoint and authentication details.

## Next stepsDirect link to heading(next-steps)

You have connected an AKS cluster to Harness GitOps using Azure Workload Identity Federation, with no stored kubeconfigs or static credentials.
- [Create a GitOps cluster with GKE Workload Identity](../../../../continuous-delivery/use-gitops/gitops-entities/clusters/create-cluster-with-gke-wif.md): Set up keyless authentication for a GKE cluster.
- [Create a GitOps cluster with IAM](../../../../continuous-delivery/use-gitops/gitops-entities/clusters/create-cluster-with-iam.md): Connect a cluster using IAM-based authentication.
- [Use secrets for cluster credentials](../../../../continuous-delivery/use-gitops/gitops-entities/clusters/use-secrets-for-cluster-credentials.md): Connect a cluster with stored credentials instead of workload identity.

| [Previous Create a GitOps cluster with IAM role](../../../../continuous-delivery/use-gitops/gitops-entities/clusters/create-cluster-with-iam.md) | [Next Create a GitOps cluster with GKE Workload Identity](../../../../continuous-delivery/use-gitops/gitops-entities/clusters/create-cluster-with-gke-wif.md) |

Last updated 1 month ago

Was this helpful?
```bash
az aks update -g "$RESOURCE_GROUP" -n "$CLUSTER_NAME" \

--enable-azure-rbac
```
 --enable-aad
```bash
--enable-oidc-issuer \

--enable-workload-identity
```
```bash
OIDC_ISSUER_URL=$(az aks show -g "$RESOURCE_GROUP" -n "$CLUSTER_NAME" --query "oidcIssuerProfile.issuerUrl" -o tsv)
echo "OIDC Issuer URL: $OIDC_ISSUER_URL"
```
```php
IDENTITY_NAME="gitops-managed-identity"
az identity create --name "$IDENTITY_NAME" --resource-group "$RESOURCE_GROUP"
```
```bash
CLIENT_ID=$(az identity show --name "$IDENTITY_NAME" --resource-group "$RESOURCE_GROUP" --query clientId -o tsv)
echo "Client ID: $CLIENT_ID"

TENANT_ID=$(az account show --query tenantId -o tsv)
echo "Tenant ID: $TENANT_ID"
```
```