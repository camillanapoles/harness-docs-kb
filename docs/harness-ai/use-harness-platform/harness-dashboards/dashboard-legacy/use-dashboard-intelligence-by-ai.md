---
title: "use-dashboard-intelligence-by-ai"
path: /harness-ai/use-harness-platform/harness-dashboards/dashboard-legacy/use-dashboard-intelligence-by-ai.md
depth: 4
in_degree: 5
out_degree: 6
images_b64: 1
---
### Create a widget using Harness AIDirect link to heading(create-a-widget-using-harness-ai)

You first create your dashboard, and then you ask Harness AI to set up your widget.

To create a widget using Harness AI, do the following:

Dashboards are created inside a folder. If you do not specify a folder, the dashboard saves in the Custom Dashboards root folder.
1. In Harness, select **Dashboards**.
2. In **Dashboards**, select **\+ Dashboard**.
3. In the **Create a Dashboard**, under Folder, select **Shared Folder**.
4. In the **Name** field, enter a name for your dashboard.
5. \(Optional\) In the **Tags** field, type a tag name, press Enter to create the tag, then click Continue.
6. Click **Edit Dashboard** to proceed.
7. Select **Create a widget using AI**. The Harness AI dialog opens.
8. Select the explore within the module for which you want to generate a visualization. In this example, under **Continuous Integration**, select **Builds and Repositories**.
9. Enter your query. For example, you could enter "Total builds over time for the last 30 days."
Harness AI generates the tile.
10. To add additional tiles, select your module and enter another query. In this example, we've selected **AWS** and entered "Total cost by Region."
11. Continue selecting explores under modules and entering queries to add additional tiles.

### Best practices and guidelines for Dashboard Intelligence by AIDirect link to heading(best-practices-and-guidelines-for-dashboard-intelligence-by-ai)
- When constructing a query, it is important to avoid unnecessary information. The more concise and direct the query is, the better it will be. Avoid using irrelevant details, and focus on the essential information that is required.
**Recommended**
"Project id, git repository, git event type, error message and failure rate. Filter for the last 72 days. Filter repository failure rate > 0. Make this a table."
**Not recommended**
"Construct a detailed table for me that presents project id, git repository, git event type, error message and failure rate. This should be filtered for the last 72 days, and I would like to have the failure rate greater than 0."
- Break your query into smaller, bite-sized sentences. Explicitly tell the agent your intentions \(for example, filtering, pivots, table calculations, and so on\) instead of chaining instructions into a single sentence.
**Recommended**
"Show me total costs. Pivot by region. Filter for the last 30 days. Include a table calculation returning yes if region is "us-west1" else no."
**Not recommended**
"Show me total costs by region within the last 30 days with a table calculation returning yes if region is "us-west1" else no."
- If you have trouble with a particular data point, pass both the table name and the field name in the prompt. For example, if you want to view your feature flags by segment environment, you could enter the following prompt: What are my total feature flags? Pivot by segments environment.
![][img-1]

### Dashboard Intelligence by AI tipsDirect link to heading(dashboard-intelligence-by-ai-tips)
- When you ask AI to plot something "by" another dimension, it enforces a pivot in the visualization. For example, you can say: "Show me total deployments by project."
- For table calculations or string filters, wrap the expression in double quotes, for example: Include a table calculation returning yes if region is "us-west1" else no.
- For number filters, use operators instead of words \(for example, use ">" instead of "greater than"\).
- You can change the order of each statement. For example, switching the table calculation instruction with filter instruction helps with generation:
 - Example before: Show me total costs. Pivot by region. Include a table calculation returning yes if region is "us-west1" else no. Filter for the last 30 days.
 - Example after: Show me total costs. Pivot by region. Filter for the last 30 days. Include a table calculation returning yes if region is "us-west1" else no.

| [Previous Use dashboard actions](../../../../harness-ai/use-harness-platform/harness-dashboards/dashboard-legacy/use-dashboard-actions.md) | [Next Pipeline Insights](../../../../harness-ai/use-harness-platform/harness-dashboards/dashboard-legacy/pipeline-insights-field-reference.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Dashboard Intelligence by Harness AI is your copilot for dashboard creation in Harness. This feature is available directly in the **Dashboard Editor** when you create or edit a dashboard. For more information on AI, go to [Overview of AI](../../../../harness-ai/use-harness-ai/harness-ai.md).

**IMPORTANT**

You must in your Harness account to use this feature.

This topic provides details on the current features, limitations, and best practices for dashboard engineering.

**NOTE**

Although the documentation is written in English and assumes an English-speaking user, Dashboard Intelligence by AI's natural language widget generation is not limited to English.

#### Before you beginDirect link to heading(before-you-begin)
- [Dashboards overview](../../../../harness-ai/use-harness-platform/harness-dashboards/dashboard-legacy/dashboards-overview.md)
- [Create Dashboards](../../../../harness-ai/use-harness-platform/harness-dashboards/dashboard-legacy/create-dashboards.md)
- [Create visualizations and graphs](../../../../harness-ai/use-harness-platform/harness-dashboards/dashboard-legacy/create-visualizations-and-graphs.md)
- [Overview of Harness AI](../../../../harness-ai/use-harness-ai/harness-ai.md)

#### Supported query typesDirect link to heading(supported-query-types)

Dashboard Intelligence by AI currently supports three levels of Business Intelligence abstractions: quick queries, constrained queries, and custom queries.

**Quick queries**

Quick queries provide quick answers to high-level data questions. These queries include rollups and non-filtered interests, for example:
- What are my total AWS costs?
- What is my deployment failure rate?
- What count of my feature flags are active?

**Constrained queries**

Constrained queries add filter constraints for deliberate answers. Constrained queries typically involve a time filter, for example:
- What are my total AWS costs? Filter for the last 45 days.
- What is my daily deployment success rate? Filter for the last 60 days.
- What is my monthly build count? Filter for the last 90 days.

**Custom queries**

Custom queries involve custom fields. Currently, Dashboard Intelligence by AI only supports table calculations, for example:
- What are my AWS total costs? Pivot by region. Filter for the last 30 days. Include a table calculation returning yes if region is "us-west1", else no. Make this a table.

#### Supported visualization typesDirect link to heading(supported-visualization-types)

Dashboard Intelligence by AI infers the most relevant data visualization for the natural language query by default. If you want to bypass the inference and enforce an explicit visualization type, explicitly state the desired visualization type in your query. For example, "What is my monthly deployment count? Filter for the past 12 months. Make this a line chart."

Dashboard Intelligence by AI currently supports the following visualization types:
- Bar
- Column
- Line
- Pie
- Scatterplot
- Single Value
- Table

Dashboard Intelligence by AI does not currently support customizing visualization optics within the natural language query itself. This constraint includes titles, color preferences, and so on.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
