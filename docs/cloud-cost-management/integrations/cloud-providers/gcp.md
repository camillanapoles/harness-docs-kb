---
title: "gcp"
path: /cloud-cost-management/integrations/cloud-providers/gcp.md
depth: 3
in_degree: 2
out_degree: 7
images_b64: 0
---
### Before you startDirect link to heading(before-you-start)

To ensure a smooth and error-free setup experience, set up GCP Billing Export before launching the Harness wizard. This will allow you to progress through the setup without delays or missing prerequisites.

**Why is Billing Export required?**

Harness Cloud & AI Cost Management \(CACM\) analyzes your cloud spending by accessing detailed billing data from your GCP account. The billing export automatically sends your cost and usage data to BigQuery, where Harness can securely read it.

⚠️ GCP Billing Export Table Limitations and CMEK Restrictions When setting up a connector for GCP Billing Export, keep the following limitations and guidelines in mind:
- GCP does not support copying data across regions if the source table uses CMEK.
- GCP also does not allow copying data from Materialized Views.
- If your organization enforces CMEK policies, consider creating a new dataset without CMEK enabled specifically for the integration.
- It is recommended to create the dataset in the US region, as it offers the most compatibility with GCP billing export operations.
- Use datasets with default \(Google-managed\) encryption when configuring the connector.
* * *

#### Step 1: Set up the billing exportDirect link to heading(step-1-set-up-the-billing-export)
1. Go to **Billing → Billing export**.
2. Enable **Export detailed billing data to BigQuery**.
3. Choose a billing-enabled project and dataset.
4. Enable:
  - 📅 **Daily cost detail**
  - 📊 Export type: `Detailed usage cost data`
5. Note the **Dataset Name** and **Table Name** for the wizard.

[More Help → GCP Billing Export Guide](https://cloud.google.com/billing/docs/how-to/export-data-bigquery-setup)
* * *

#### Step 2: Grant permissionsDirect link to heading(step-2-grant-permissions)
1. Go to **BigQuery → Your Project → Dataset**.
2. Click **Share Dataset**.
3. Add the following service account as a **Viewer**: `<account-id>@<project-id>.iam.gserviceaccount.com`
* * *

**TIME FOR DATA DELIVERY**

It may take up to **24 hours** for GCP to begin delivering cost and usage data. You can still proceed through the wizard, but the connection test may fail if data isn’t yet available.

In the meantime, explore the optional requirements and feature integrations available in Harness CACM, these will be available to select in your **Choose Requirements** step of the connection wizard:
- [Resource Inventory Management](../../../cloud-cost-management/cost-reporting/bi-dashboards/overview.md).
- [Optimization by AutoStopping](../../../cloud-cost-management/cost-optimization/autostopping-rules/1-auto-stopping-rules.md).
- [Cloud Governance](../../../cloud-cost-management/cost-governance/asset-governance/1-asset-governance.md).
* * *

### Interactive guideDirect link to heading(interactive-guide)

Connect your GCP account to Harness using the connector wizard. Watch the walkthrough below, or follow the for the full detail on each step.

Add GCP Cloud Cost Connector in Harness

### Step-by-Step guideDirect link to heading(step-by-step-guide)

#### Step 1: Add GCP account detailsDirect link to heading(step-1-add-gcp-account-details)
1. In the wizard, enter a name for your connector \(e.g., `gcp-demo-prod`\).
2. Specify **Project ID**.
3. \(Optional\) Add a description and tags to help identify this connector later.
4. Click **Continue**.

#### Step 2: Select or create a billing exportDirect link to heading(step-2-select-or-create-a-billing-export)

Cloud Billing export to BigQuery enables you to export detailed Google Cloud billing data \(such as usage and cost estimate data\) automatically throughout the day to a BigQuery dataset that you specify.
1. If your Billing Export already exists, select it from the list.
2. If not, return to GCP and follow the steps in the section to create one.
3. Once the Billing Export appears in the list, select it and click **Continue**.

#### Step 3: Choose requirementsDirect link to heading(step-3-choose-requirements)
1. **Cost Visibility** is selected by default and is required.
2. \(Optional\) You can enable any of the following features \(they can also be added later\):
  - Resource Inventory Management
  - Optimization by AutoStopping. If selected, you can select granular permissions for AutoStopping by clicking **Continue**
  - Cloud Governance
3. Click **Continue**.

#### Step 4: Authentication \(Conditional\)Direct link to heading(step-4-authentication-conditional)

If you have selected **Optimization by AutoStopping** or **Cloud Governance**, in previous step, you can set up Authentication. If not selected, this step will not be prompted.

You can enable authentication for your GCP account via
- Service Account with Custom Role: Created with [custom permissions](../../../cloud-cost-management/resources/feature-permissions.md)
- [OIDC Authentication](../../../cloud-cost-management/resources/oidc-auth.md): Federated access with no stored credentials

#### Step 5: Grant permissionsDirect link to heading(step-5-grant-permissions)

Based on what you selected in **Step 3 - Choose Requirements**, you will be prompted to grant permissions to your service account alongwith the steps to be followed.

Review [Feature Permissions](../../../cloud-cost-management/resources/feature-permissions.md) for CACM to understand the minimum roles or permissions needed for every CACM feature.

#### Step 6: Verify the connectionDirect link to heading(step-6-verify-the-connection)
1. Harness will attempt to validate the connection using your inputs.
2. If this step fails, it is usually because GCP has not yet delivered the first billing export.
  - Wait up to **24 hours** after setting up the billing export before trying again.
3. Once validated, click **Finish Setup**.
* * *

🎉 You’ve now connected your GCP account and enabled cost visibility in Harness.
* * *

### Next stepsDirect link to heading(next-steps)

Once your data is flowing, explore the tools available in Harness CACM to help you manage and reduce your cloud spend:
- [View and Create Perspectives](../../../docs/cloud-cost-management/use-ccm-cost-reporting/ccm-perspectives/creating-a-perspective.md) to visualize cloud usage and trends.
- Create [Budgets and Alerts](../../../cloud-cost-management/cost-governance/budgets/create-a-budget.md) to monitor spend thresholds.
- Use [BI Dashboards](../../../cloud-cost-management/cost-reporting/bi-dashboards/overview.md) to visualize cloud usage and trends.
- Revisit optional integrations:
 - [Resource Inventory Management](../../../cloud-cost-management/cost-reporting/bi-dashboards/overview.md).
 - [Optimization by AutoStopping](../../../cloud-cost-management/cost-optimization/autostopping-rules/1-auto-stopping-rules.md).
 - [Cloud Governance](../../../cloud-cost-management/cost-governance/asset-governance/1-asset-governance.md).

| [Previous AWS](../../../cloud-cost-management/integrations/cloud-providers/aws.md) | [Next Azure](../../../cloud-cost-management/integrations/cloud-providers/azure.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.