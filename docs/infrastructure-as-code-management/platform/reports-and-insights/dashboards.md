---
title: "dashboards"
path: /infrastructure-as-code-management/platform/reports-and-insights/dashboards.md
depth: 3
in_degree: 1
out_degree: 6
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

The IaCM Dashboard is designed to help you:
- Visualize the **count of workspaces** by organization and project.
- List **modules in use** and identify how many workspaces are using them. Go to [Harness module registry](../../../infrastructure-as-code-management/registry/module-registry/module-registry-overview.md) to review how modules are tracked.
- Create visualizations based on **workspace tags** \(for example, "team:europe"\) to better understand resource allocation.
- **Monitor provider compliance** across your infrastructure:
 - Track what percentage of workspaces are using [**OpenTofu**](https://opentofu.org/) or Terraform.
 - Identify projects using outdated or non-compliant provider versions.
 - Ensure standardization across cloud providers and tools.

**OPENTOFU MIGRATION**

Harness supports all OpenTofu versions, and Terraform MPL versions up to 1.5.x. Any BSL versions \(from 1.6.0\) are not supported. Follow this [**OpenTofu migration guide**](https://opentofu.org/docs/intro/migration/) to transition from Terraform to OpenTofu and leverage the benefits of this open-source alternative.
* * *

Create a new IaCM dashboard to visualize your workspace data, from the count of workspaces by organization and project to modules in use and workspace tags.

Add Dashboards in Harness

Learn how to add visualizations to measure workspace counts by organization and project with this guide:

Add Visualization in IaCM Dashboard

Follow these steps to download and share your reports:

Download Workspace Dashboard Reports
* * *

## Dashboard customizationDirect link to heading(dashboard-customization)

Harness Dashboards provide flexible customization options to tailor your analytics experience. Here is an overview of available features:

**ADVANCED DASHBOARD FEATURES**

Go to the [Harness Dashboards documentation](../../../harness-platform/use-harness-platform/harness-dashboards.md) to review advanced dashboard capabilities, filters, and best practices.

### AddDirect link to heading(add)

Add the following elements to your dashboard:
- **Visualization**: Create visualizations to display key metrics.
- **Text**: Add textual explanations or notes.
- **Markdown**: Include formatted content for better readability.
- **Button**: Add interactive buttons for quick actions.

### FiltersDirect link to heading(filters)

Add new filters to refine your dashboard view:
- By **modules**.
- By **workspace tags**.
- By **workspaces**.

**MODULE USAGE METRICS**

Displays modules in use by your workspaces, regardless of their origin, for example OpenTofu, Harness, or RDS.

### SettingsDirect link to heading(settings)

Customize dashboard behavior with the following settings:
- **Timezone options**: Adjust to your preferred timezone.
- **Run on load**: Automatically load data when the dashboard opens.
- **Allow full screen mode**: Enable full-screen viewing for visualizations.
- **Automatic refresh**: Set a refresh frequency for real-time updates.

### Quick layoutDirect link to heading(quick-layout)

Quickly adjust your dashboard layout with predefined tile sizes:
- **XL**: 1 tile across.
- **S**: 4 tiles across.
* * *

Go to [Workspace settings](../../../infrastructure-as-code-management/platform/workspaces/workspace-tabs.md) and [IaCM best practices](../../../infrastructure-as-code-management/troubleshooting-and-resources/iacm-best-practices.md) to get the most out of Harness IaCM.

| [Previous Output Parameters](../../../infrastructure-as-code-management/platform/reports-and-insights/output-variables.md) | [Next Platform Integrations](../../../infrastructure-as-code-management/platform/platform-integrations.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Custom Dashboards provide a fully integrated BI experience powered by IaCM data, offering deep visibility into workspace metrics and insights not typically surfaced elsewhere in the platform.