---
title: "create-widgets"
path: /harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/create-widgets.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Add data, text, panel, and tab elements to a dashboard.
- Build widget queries with the visual builder or HQL code editor.
- Apply dashboard and widget filters, variables, and time ranges.
- Configure tables, metrics, charts, and formatting.
- Arrange widgets and resolve common configuration issues.

## Before you beginDirect link to heading(before-you-begin)

You need permission to edit the dashboard and access to the data sources used by its widgets. Open the dashboard and select **Edit** before adding or changing widgets.

Review [Harness Query Language \(HQL\)](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/harness-query-language.md) if you plan to write queries directly instead of using the visual builder.

## Add a widgetDirect link to heading(add-a-widget)

The **New Widget** menu provides **Data Widget**, **Text Widget**, and **Panel**. **Tabs** is also available in environments where the tabs container is enabled.

To add a data widget:
1. Open the dashboard and select **Edit** in the header.
2. Select **New Widget**, then select **Data Widget**.
3. Select **Table**, **Metric Card**, **Donut Chart**, **Bar Chart**, **Column Chart**, **Line Chart**, **Area Chart**, or **Scatter Chart**.
4. Replace the **New Widget** title with a descriptive name and add an optional subtitle.
5. Use the **Data** tab to configure the query and the **Customizations** tab to configure presentation settings.
6. Review the preview, then select **Add Widget**.

The following video provides a walkthrough of the data widget workflow:

### Widget typesDirect link to heading(widget-types)

Type

Purpose

**Data Widget**

Query a data source and display the result as a table, metric, donut, or Cartesian chart.

**Text Widget**

Add static Markdown content, such as titles, explanations, notes, and links.

**Panel**

Group related widgets in a container with a configurable layout.

**Tabs**

Organize content into labeled tab views when this container is available in your environment.

### Widget actionsDirect link to heading(widget-actions)

In edit mode, hover over a widget to display its available actions:
- **Edit:** Open a data widget's query and display settings.
- **Clone:** Duplicate the widget with the same configuration.
- **Delete:** Remove the widget after confirmation.

Available actions depend on the widget type. To change a text widget, select its text directly in edit mode.

## Configure data and queriesDirect link to heading(configure-data-and-queries)

The **Data** tab defines the information that a data widget displays. Use the **Builder** tab for common query patterns or the **Code** tab to write HQL directly.

### Choose a datasourceDirect link to heading(choose-a-datasource)

A datasource determines which data the widget can access. The full list depends on your permissions and the modules enabled in your account. Examples include:

Datasource

Description

**CCM Cloud Costs Daily**

Daily cost data across AWS, Azure, and GCP.

**CD Pipeline Execution Summary**

CD pipeline runs, including status, duration, trigger type, branch, environment, and MTTR.

**CI Pipeline Execution Summary**

CI build runs, including status, duration, trigger type, branch, and license tier.

**Universal Pipeline Executions**

Cross-module pipeline executions, including status, duration, trigger, and policy violations.

**Licensing Billing Raw Events**

Billing event data with usage metrics at the org and account level.

**STO Security Scans**

Security scan results, including vulnerabilities, severity, scan tool, and target.

**Artifact Registry**

Artifact, version, and registry metadata.

**Organizations**

Organization-level metadata across modules.

**Projects**

Project-level metadata across modules.

### Use the visual builderDirect link to heading(use-the-visual-builder)

The builder provides controls for the following query elements:
- **Choose data:** Select an event, entity, metric, or view. In environments where the choose-data experience supports joins, you can add equality joins across up to four sources.
- **Columns:** Select fields and optionally apply aggregation or time granularity. Standard field aliases are generated from the selections.
- **Table calculations:** Select **Add Table Calculation** to project a named HQL formula, such as a ratio that references other selection aliases. Table calculations are selection-scoped and cannot be used as `${name}` variables in filters.
- **Filters:** Add field conditions and combine them with **Match all** \(AND\) or **Match any** \(OR\), including nested groups. Use aggregate filters for HAVING conditions.
- **Group By:** Group results by selected fields or time granularity.
- **Sort By:** Choose one or more columns and ascending or descending order.
- **Limit:** Set the maximum number of rows to return.

The builder generates HQL and updates the preview as you configure the query.

### Use the code editorDirect link to heading(use-the-code-editor)

Select the **Code** tab to write HQL directly. The editor supports syntax highlighting, inline validation, **Format**, **Run Query**, **Reset**, and a variables editor.

Go to [Harness Query Language \(HQL\)](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/harness-query-language.md) for the complete syntax reference.

**Builder compatibility**

Switching from **Builder** to **Code** preserves the query. Switching back is possible only when the builder can represent it. Nested AND/OR filters and table calculations are supported. Use **Code** for CTEs, unions, distinct results, offsets, query variables, and other unsupported expressions.

### Filter widgetsDirect link to heading(filter-widgets)

Dashboard filters and widget query filters serve different purposes:
- **Dashboard filters:** Use the filter bar below the dashboard header to manage variables, select a time range, and add field filters. When you configure a field filter, choose the widgets and field mappings to which it applies. A filter does not necessarily affect every widget.
- **Widget filters:** Use the query's filter controls to apply conditions only to the widget that you are editing.

List and map fields appear as supported filter fields only when the schema provides the required facet metadata. These filters support `in` and `!in`. Map filters also require a map key, and changing that key clears the selected values.

Use dashboard filters for values that viewers should be able to change across compatible widgets. Use widget filters for conditions that must always apply to one widget.

### Use variables and time rangesDirect link to heading(use-variables-and-time-ranges)

Reference query variables with `${variableName}` syntax. Variables can come from widget configuration, dashboard filters, or global filters. When variables share a name, variables generated from all global filters take priority over per-filter variables, which take priority over widget variables.

The widget editor provides **Last 1 Day**, **Last 7 Days**, **Last 1 Month**, **Last 3 Months**, and custom fixed-date ranges. A global time range takes priority over a widget time range. If the widget's time field is **None**, its selected range is not applied.

A custom query can use `${timeRangeFilter}` for a complete time-range expression:

The runtime also binds `${start_time}`, `${end_time}`, and `${prev_start_time}` when the widget has a time field and resolvable range. Do not reuse these names for custom variables.

## Customize widgetsDirect link to heading(customize-widgets)

The **Customizations** tab controls data mapping and presentation. Available settings depend on the widget type.

### TableDirect link to heading(table)

Tables support the following settings:

Setting

**Show Pagination**

Split large result sets into pages.

**Column order**

Reorder or hide result columns.

**Row groups**

Group rows by selected fields.

**Pivot table**

Arrange row groups, column labels, and metrics as a pivot table.

**Column Formatting**

Configure value, number, date, currency, duration, and file-size formatting.

**Cell style and links**

Use supported cell renderers, conditional styling, and URL mappings.

### Metric CardDirect link to heading(metric-card)

Metric cards support the following settings:

**Value Column**

Select the query result column that supplies the metric.

**Value type**

Format the value as a number, percentage, duration, file size, currency, date, or another supported type.

**Decimal places**

Control precision for applicable value types.

**Show Delta**

Compare the current value with the preceding time window of equal duration.

**Display Mode**

Show the comparison as **Percentage**, **Absolute**, or **Both**.

**Invert Colors**

Reverse delta colors for metrics where a decrease is an improvement.

### Donut ChartDirect link to heading(donut-chart)

Donut charts support the following settings:

**Categories** and **Value**

Map query columns to segment names and values.

**Color Column**

Optionally use a query column for segment colors instead of the palette.

**Show Center Total** and **Center Title**

Display and label the total in the center.

**Center Value Format**

Format the center value.

**Legend**

Show or hide the legend and configure its position and font size.

**Tooltip & sorting**

Show values on hover and optionally sort segments by value.

**Alignment and padding**

Control chart placement and spacing.

### Cartesian chartsDirect link to heading(cartesian-charts)

Bar, column, line, area, and scatter charts use Cartesian series. The configuration also supports dashed-line series. You can configure:
- **Series mapping:** Map the X-axis and one or more Y-axis columns.
- **Grouped series:** Split rows into multiple series with grouping columns.
- **Dual Y-axes:** Map measures to left and right axes when their scales differ.
- **Stacking:** Accumulate grouped values instead of plotting them independently.
- **Axes:** Control axis visibility, title, location, range, scale, grid lines, ticks, and formatting.
- **Legend and tooltip:** Configure visibility, position, and displayed values.
- **Data point limit:** Control downsampling for dense series.
- **Interactions and padding:** Enable supported range or interval selection and adjust chart spacing.

### Text WidgetDirect link to heading(text-widget)

Text widgets support static Markdown content, font sizes, text alignment, and optional links. They do not run queries and do not count toward the dashboard's non-text widget limit.

### PanelDirect link to heading(panel)

Panels group related widgets into one container. Available layout patterns are:

Pattern

Behavior

**Compact**

Remove gaps while preserving widget sizes.

**Balanced grid**

Arrange widgets in two equal columns.

**Three-column grid**

Arrange widgets in three equal columns.

**Full-width stack**

Stack widgets in full-width rows.

### TabsDirect link to heading(tabs)

When available, tabs organize content into labeled views. Add, rename, and populate tabs to separate related groups of content without placing every widget on one canvas.

## HQL quick referenceDirect link to heading(hql-quick-reference)

Go to [Harness Query Language \(HQL\)](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/harness-query-language.md) for the complete grammar, operations, functions, variables, and builder compatibility details.

### Common operatorsDirect link to heading(common-operators)

Operator

Example

`=`

Equals

`service = "api"`

`!=`

Does not equal

`status != "success"`

`>`, `>=`

Greater than or greater than or equal

`duration > 100`

`<`, `<=`

Less than or less than or equal

`duration <= 500`

`in`, `!in`

Matches or excludes values in a list

`service in ["api", "web"]`

`contains`, `!contains`

Contains or excludes specified text

`name contains "pay"`

`=~`

Matches a regular expression

`name =~ "^api.*"`

`is null`, `is not null`

Checks for a null value

`error is not null`

`is empty`, `is not empty`

Checks for an empty value

`tags is not empty`

### Common functionsDirect link to heading(common-functions)

Function

`count()`

Total number of records.

`sum(field)`

Total of all values in a field.

`avg(field)`

Average of all values.

`min(field)`

Smallest value.

`max(field)`

Largest value.

`distinct_count(field)`

Number of unique values.

`median(field)`

Middle value \(50th percentile\).

`p95(field)`

95th percentile.

`p99(field)`

99th percentile.

## Format valuesDirect link to heading(format-values)

Metric values, table columns, donut totals, and chart axes support type-specific formatting.

Example input

Example output

**Auto**

Detect the format and scale large numbers.

`1234`

`1.23K`

**Integer**

Whole number with optional scaling.

`1K`

**Decimal**

Configurable decimal places.

`1234.5678`

`1,234.57`

**Percentage**

Number followed by a percent sign.

`99.5%`

**Duration**

Convert milliseconds to readable time.

`3661000`

`1h 1m 1s`

**File Size**

Convert bytes to readable file size.

`1048576`

`1 MB`

**Currency**

Format a number with a currency code and display convention.

`1234.5`

`$1,234.50` for USD

**Ordinal**

Add an ordinal suffix.

`1`

`1st`

**Date**

Convert epoch milliseconds to a formatted date.

`1704067200000`

`Jan 1, 2024`

**Raw**

Display the unformatted value.

Table timestamp columns support **Locale**, **UTC**, **ISO**, and **Raw** formats, with additional controls for time-only, date-only, month-and-year, and date-and-time presentation.

## Arrange widgetsDirect link to heading(arrange-widgets)

Dashboards use a 12-column grid. Drag a widget by its header to reposition it or drag its lower-right handle to resize it. Widgets snap to the grid and move to avoid overlap. Select **Auto-Arrange** in the dashboard actions menu to compact the layout.

The default grid row height is 48 pixels. Most widgets can use up to 12 columns and 20 rows. Text widgets can use up to six rows. Metric cards require at least two columns and three rows.

The dashboard allows up to 24 top-level non-text widgets by default. Text widgets are excluded from this limit.

## TroubleshootingDirect link to heading(troubleshooting)

### Widget shows no dataDirect link to heading(widget-shows-no-data)

If a widget shows no data, try the following:
- Run the query in **Code** and verify that it returns rows.
- Confirm that the selected datasource and field names are correct.
- Review dashboard and widget filters, removing them one at a time to identify restrictive conditions.
- Widen the time range to cover a period that contains data.

### Query returns an errorDirect link to heading(query-returns-an-error)

If a query returns an error, try the following:
- Review the editor's inline validation message.
- Confirm that field names match the datasource schema and use the correct case.
- Check aggregation and grouping compatibility.
- Define every referenced `${variableName}` and verify its value.

### Query does not open in the builderDirect link to heading(query-does-not-open-in-the-builder)

Continue editing in **Code**. CTEs, unions, offsets, variables, and some advanced expressions cannot be represented in the visual builder. Nested AND/OR filters and aliased table calculations are supported and do not require this fallback.

### Dashboard filter does not affect a widgetDirect link to heading(dashboard-filter-does-not-affect-a-widget)

Verify that the filter applies to the widget and maps to a compatible datasource field. For list and map fields, confirm the required facet metadata, element types, and map key.

### Time range has no effectDirect link to heading(time-range-has-no-effect)

Select a time field other than **None**. For a custom query, reference `${timeRangeFilter}` or the reserved `${start_time}` and `${end_time}` variables where required.

### Widget cannot be added or clonedDirect link to heading(widget-cannot-be-added-or-cloned)

Check whether the dashboard has reached the default limit of 24 non-text widgets. Remove unused widgets or use a text widget for static content.

## Next stepsDirect link to heading(next-steps)
- Go to [Dashboards user guide](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/dashboards-user-guide.md) for end-to-end dashboard management, query, filter, and layout guidance.
- Go to [Dashboards overview](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/overview.md) to browse built-in dashboards and dashboard concepts.
- Go to [AI-assisted dashboards](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/ai-assisted-dashboard.md) to create widgets from natural-language descriptions.
- Go to [Harness Query Language \(HQL\)](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/harness-query-language.md) for the complete query syntax reference.

| [Previous Create a dashboard](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/create-dashboard.md) | [Next Harness Query Language \(HQL\)](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/harness-query-language.md) |

Last updated 18 hours ago

Was this helpful?
```
find event span
| filter ${timeRangeFilter}
| select { * }
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Widgets are the building blocks of a dashboard. Use data widgets to visualize query results, text widgets to add static content, and panels or tabs to organize related content.

This topic explains how to add widgets, configure data and filters, customize their appearance, and arrange them on the dashboard grid.