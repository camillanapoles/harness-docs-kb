---
title: "create-visualizations-and-graphs"
path: /harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-legacy/create-visualizations-and-graphs.md
depth: 5
in_degree: 5
out_degree: 2
images_b64: 0
---
### Related conceptsDirect link to heading(related-concepts)

| [Previous Create dashboards](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-legacy/create-dashboards.md) | [Next Create conditional alerts](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-legacy/create-conditional-alerts.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can add an eye-catching chart to any query result set on the Explore. The Dashboard keeps query details and visualization configuration data together, so when you share a query, recipients get the picture as well as the data.

This topic explains how to create visualizations that best show off your data.

#### Before you beginDirect link to heading(before-you-begin)
- [Create Dashboards](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-legacy/create-dashboards.md)

#### Step: Choose a visualization typeDirect link to heading(step-choose-a-visualization-type)

Once you’ve created and run your query, click the Visualization tab in the Explore to configure visualization options for the query. Use the chart buttons to pick the visualization type that’s right for the data.
1. Create and run your query.
2. Click the **Visualization** tab to start configuring your visualization options.
3. Use the chart buttons to pick the visualization type that’s right for the data. Go to [Visualization types](https://docs.looker.com/exploring-data/visualizing-query-results/visualization-types) for the full list of available types.

#### Step: Fine-tune your visualizationsDirect link to heading(step-fine-tune-your-visualizations)

You can customize a visualization to make the data more readable and to add visual styling, for example:
- Customize visualizations with chart settings
- Include multiple visualization types on a single chart
- Create stacked charts with multiple visualization types

**Customize Visualizations with Chart Settings**

To see the visualization options available for a particular visualization type, click that type on the [Visualization types](https://docs.looker.com/exploring-data/visualizing-query-results/visualization-types) documentation page.
1. In **Visualization**, click **Edit**. The edit options vary depending on the visualization type.
2. Click the **Plot** tab. Go to [Visualization types](https://docs.looker.com/exploring-data/visualizing-query-results/visualization-types) for details on each option.

**Include Multiple Visualization Types on a Single Chart**

You can also create charts that include more than one visualization type:
1. In **Visualization**, click **Edit**. The edit options vary depending on the visualization type.
2. Click the **Series** tab.
3. In the **Customizations** section, you’ll see an entry for each series in the chart. Click the arrow next to the series you want to change to display its customization options.
4. In the **Type** box, select the type of visualization to use for that series.
Charts with multiple series types always layer line and scatter series in front, then they layer area, column, and bar series.
You can alter the layering order of column, bar, and area series by changing the series’ positions in the data table and clicking the **Run** button. The leftmost series will layer on top and the rightmost series will layer on the bottom.

**Create Stacked Charts with Multiple Visualization Types**

You can include stacked series in a chart with multiple visualization types. All the series of the same type as the chart overall will be stacked together; series of other types will not stack.
1. In **Visualization**, click **Edit**. The edit options vary depending on the visualization type.
2. Click the **Series** tab.
3. To create a stacked chart that uses multiple y-axes, drag any series to a different axis in the **Y** menu. The stacked series will appear together, but all other series can be moved independently. Go to [Creating stacked charts](https://docs.looker.com/exploring-data/visualizing-query-results#creating_stacked_charts_with_multiple_visualization_types) for more detail.