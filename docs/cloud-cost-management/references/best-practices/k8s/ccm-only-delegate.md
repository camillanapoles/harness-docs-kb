---
title: "Create delegate token for account level"
path: /cloud-cost-management/references/best-practices/k8s/ccm-only-delegate.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
# Create delegate token for account level
resource "harness_platform_delegatetoken" "test" {
name = "test token"
account_id = "account_id"
}
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

## Provision a CACM only delegate via a Helm chartDirect link to heading(provision-a-cacm-only-delegate-via-a-helm-chart)

### OverviewDirect link to heading(overview)

Because Delegates are a Harness platform offering, they can potentially be used for other modules other than CACM. In this example, we are setting specific parameters to ensure that the service account of the Delegate is read only and preventing the running of scripts:

```
--set k8sPermissionsType=CLUSTER_VIEWER \
--set-json custom_envs='[{"name":"BLOCK_SHELL_TASK","value":"true"}]'
```
### Resource requirementsDirect link to heading(resource-requirements)

Gathering fine-grain metrics in the cluster is memory intensive. In an effort to ensure we do not run out of memory and terminate the pod, the following sizing guidelines are recommended:

\# Nodes in the Cluster

CPU \(Cores\)

MEM \(Mi\)

`<= 100`

1

3814

`101 - 200`

2

7629

`201 - 300`

3

11444

`301 - 400`

4

15258

`401 - 500`

5

19073

### Helm chartDirect link to heading(helm-chart)

```
helm upgrade -i helm-delegate --namespace harness-delegate-ng --create-namespace \

harness-delegate/harness-delegate-ng \

--set delegateName=helm-delegate \

# Can be found in the Account Settings page.
--set accountId=< Your Harness Account ID > \

# can be found by going to Account Settings > Account Resources > Delegates > Tokens and either copy the
# default_token or by creating a new specific token for this install
#(https://developer.harness.io/docs/platform/delegates/install-delegates/overview/#create-a-new-delegate-token)
--set delegateToken=< Your Harness Delegate Token > \

# Prod1 = https://app.harness.io/, Prod2 = https://app.harness.io/gratis, Prod3 = https://app3.harness.io
--set managerEndpoint=https://app3.harness.io \

# Get latest version inside of Harness UI. Account Settings -> Delegates
--set delegateDockerImage=harness/delegate:24.04.82901 \

--set replicas=1 \

--set upgrader.enabled=true \

# Sets the service account of the delegate to read only
--set k8sPermissionsType=CLUSTER_VIEWER \

# Provisions a cluster role with these permissions https://github.com/harness/delegate-helm-chart/blob/main/harness-delegate-ng/templates/ccm/cost-access.yaml
--set ccm.visibility=true \

# Prevent the delegate from being used for running scripts
--set-json custom_envs='[{"name":"BLOCK_SHELL_TASK","value":"true"}]' \

# Set CPU and MEM resource limits
--set cpu=1 \

--set memory=3814
```
## Use Terraform to provision delegate tokensDirect link to heading(use-terraform-to-provision-delegate-tokens)

### OverviewDirect link to heading(overview-1)

Managing delegate tokens at scale is not ideal inside the Harness UI. You can instead manage these with Terraform using the [Harness provider](https://registry.terraform.io/providers/harness/harness/latest/docs/resources/platform_delegate_token). All CACM functionality is at the account level so ensure you only set the `account_id` parameter and do not set an organization or project.

You can then leverage the token created to provision your delegate with Terraform: `harness_platform_delegatetoken.this.value`. You can use the [Helm provider](https://registry.terraform.io/providers/hashicorp/helm/latest/docs) to directly reference the delegate token within your [delegate deployment values](https://registry.terraform.io/modules/harness/kubernetes-delegate/harness/latest).

### Terraform exampleDirect link to heading(terraform-example)

| [Previous K8s](../../../../cloud-cost-management/references/best-practices/k8s.md) | [Next Connectors For K8s and CACM K8s](../../../../cloud-cost-management/references/best-practices/k8s/k8s-and-ccm-k8s-connectors.md) |

Last updated 2 months ago

Was this helpful?
```