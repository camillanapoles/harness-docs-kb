---
title: "basic"
path: /resilience-testing/chaos-testing/infrastructure/kubernetes/dedicated-delegate/basic.md
depth: 5
in_degree: 2
out_degree: 5
images_b64: 0
---
## Install the Harness DelegateDirect link to heading(install-the-harness-delegate)

Follow the platform install guide at [Install Delegate](../../../../../harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview.md). The recommended path is the Helm chart with the **standard Delegate image** \(it ships `kubectl` and `go-template`, both of which chaos needs\).

**USING THE MINIMAL DELEGATE IMAGE**

The minimal Delegate image does not include `kubectl` or `go-template`, so chaos and discovery do not work on it out of the box. Go to for the two install options \(`INIT_SCRIPT` or custom image\).

## Create a Kubernetes infrastructureDirect link to heading(create-a-kubernetes-infrastructure)

Perform the following steps:
1. Go to **Resilience Testing → Project Settings → Resilience Test Infrastructures**.
2. Select the **Kubernetes \(Harness Infrastructure\)** tab.
3. Click **\+ New Infrastructure**. The **Create a Chaos Infrastructure with a Harness Delegate** dialog opens.
4. Pick the **environment** the infrastructure belongs to. Select a project environment. The picker also displays **Organization** and **Account** tabs, but Resilience Testing rejects environments at those scopes. Click **\+ New Environment** if you need one. Click **Continue**.
5. In the **Create New Infrastructure** form:
  - **Name, Description, Tags.** Standard Harness metadata.
  - **Storage:** choose **Inline** \(definition stored in Harness\) or **Remote** \(definition stored in a Git repository\).
  - **Deployment Type:** Kubernetes.
  - **Infrastructure Type:** Direct Connection \(Kubernetes\) or **Via Cloud Provider**.
  - **Cluster Details:**
   - **Connector:** the Kubernetes connector that reaches the target cluster.
   - **Namespace:** where the chaos runner and fault pods are created.
   - **Release name \(Advanced\):** default `release-<+INFRA_KEY_SHORT_ID>`. Leave unchanged unless you have a naming convention.
  - **Map Dynamically Provisioned Infrastructure:** enable when the target cluster is provisioned through an upstream pipeline.
  - **Scope to Specific Services:** enable to limit chaos to a subset of services within the namespace.
  - **Allow simultaneous deployments on the same infrastructure:** leave off unless you knowingly need parallel runs.
6. Click **Save**. The new infrastructure appears in the list with status **Inactive** until you enable chaos on it.

**YAML MODE**

The Visual form has a **YAML** toggle. Switching to YAML shows the `infrastructureDefinition.yaml` produced by the form, which you can edit directly or commit to Git.

**TERRAFORM ALTERNATIVE**

To create a Kubernetes infrastructure through Terraform instead, use the [`harness_chaos_infrastructure_v2` resource](https://registry.terraform.io/providers/harness/harness/latest/docs/resources/chaos_infrastructure_v2) in the [Harness Terraform provider](../../../../../harness-platform/use-harness-platform/automation/terraform-provider/harness-terraform-provider-overview.md).

## Onboard services on the new infrastructureDirect link to heading(onboard-services-on-the-new-infrastructure)

After you save the infrastructure, the **Onboard a new resilience testing infrastructure** wizard opens with Step 1 \(Select infrastructure\) already complete.
1. In Step 2, select the **Service onboarding** card. Harness discovers the services running in the infrastructure, associates probes with them, and onboards them for testing.
2. Select **Go\!** to run onboarding with the default settings. To override the defaults for the [chaos runner and Discovery Agent](../../../../../harness-platform/use-harness-platform/service-discovery/customize-agent.md), select **Configure Advanced Settings** first and complete the optional Step 3.

Go to [Automated service onboarding](../../../../../resilience-testing/shared-capabilities/services/service-discovery.md) for a walkthrough of the discovery, scanning, onboarding, and report stages.

The infrastructure status flips to **Active** when the Delegate registers the chaos runner and the discovery agent finishes its first sweep.

## TroubleshootingDirect link to heading(troubleshooting)

An organization or account environment is rejected when I create the infrastructure

Resilience Testing accepts only project environments for a Kubernetes infrastructure, even though the picker also displays **Organization** and **Account** tabs. Select a project environment in step 4, or click **\+ New Environment** to create one, then click **Continue**.

Chaos experiments and discovery do not work on the minimal Delegate image

The minimal Delegate image does not include `kubectl` or `go-template`, and chaos requires both. Install the standard Delegate image, or add the binaries with `INIT_SCRIPT` or a custom image. Go to to add the binaries.

The infrastructure stays Inactive after I save it

A new infrastructure displays **Inactive** until chaos is enabled on it. Complete the **Service onboarding** step in the wizard. If the status still does not change, run `kubectl get pods -n <delegate-namespace>` to confirm the Delegate pod is running.

| [Previous Dedicated delegate approach](../../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/dedicated-delegate.md) | [Next Limited Permissions install](../../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/dedicated-delegate/limited-permissions.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use this install when you can grant the Delegate the default `cluster-admin` role. The chaos runner inherits that role and can target any namespace in the cluster.