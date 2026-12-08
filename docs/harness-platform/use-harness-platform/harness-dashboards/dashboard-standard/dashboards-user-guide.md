---
title: "dashboards-user-guide"
path: /harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/dashboards-user-guide.md
depth: 4
in_degree: 2
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Create, edit, clone, organize, import, and delete dashboards.
- Add and configure data and text widgets.
- Build HQL queries with the visual builder or code editor.
- Apply dashboard filters, widget time ranges, and query variables.
- Customize values, chart mappings, and the dashboard layout.
- Refresh dashboard data, export CSV files, and resolve common issues.

## Before you beginDirect link to heading(before-you-begin)

You need access to **Dashboards** in the Harness platform. The data sources and fields available for queries depend on your account configuration.

To create a dashboard, you need permission to create and edit dashboards. To schedule an email export, you also need a Harness personal access token \(PAT\). Go to [Manage API keys](../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create and manage tokens.

## Dashboard fundamentalsDirect link to heading(dashboard-fundamentals)

A dashboard combines the following components:

Component

Purpose

Dashboard

A named collection of widgets, filters, variables, and layout settings.

Widget

A visualization, table, metric, or text block that occupies part of the layout.

Data source

The event, entity, metric, or view queried by a data widget.

Query

The HQL operations that retrieve and shape widget data.

A condition that limits data across compatible widgets or within one query.

Variable

A named value that makes a query reusable or connects it to a filter or time range.

Layout

The position and size of every widget on a 12-column grid.

### Dashboard listDirect link to heading(dashboard-list)

Select **Dashboards** in Harness to open the listing page. The list includes each dashboard's name, description, tags, owner, creation date, and last-updated date.

You can organize and locate dashboards with the following controls:
- **Search:** Find dashboards by name, description, or tags. Search is case-insensitive.
- **Tags filter:** Show dashboards that have all selected tags.
- **Owner filter:** Show dashboards owned by a selected user.
- **Sort:** Select **Recently Updated**, **Recently Created**, **Name \(A-Z\)**, or **Name \(Z-A\)**. The default is **Recently Updated**.
- **Pinned only:** Select the pin filter to show only pinned dashboards.
- **Recommended dashboards:** Review up to four recommended dashboards in the carousel above the list. Harness or your organization provides these starting points.

### Dashboard display modesDirect link to heading(dashboard-display-modes)

A dashboard opens in view mode. Widgets run their queries when the dashboard opens, and the header shows the title, subtitle, creation date, and last-updated date.

Select **Edit** to enter edit mode. You can then change the title and subtitle, add or configure widgets, rearrange the layout, and save or cancel your changes.

The dashboard actions menu provides **Refresh**, **Copy as JSON**, **Clone**, and, when enabled, **Export data**. In edit mode, **Auto-Arrange** compacts the layout.

## Dashboard managementDirect link to heading(dashboard-management)

### Dashboard creationDirect link to heading(dashboard-creation)
1. On the dashboard listing page, select **Create dashboard**.
2. Enter a required **Name**.
3. Optionally enter a **Description** and add up to three **Tags**.
4. Select **Create**.

Harness creates an empty dashboard and opens it so you can add widgets.

To start from an existing configuration, open the **Create dashboard** split button and select **Import from JSON**. Paste a dashboard JSON configuration and select **Import**. Harness validates the configuration and opens a new dashboard with its widgets, filters, and time range. Save the dashboard to create it.

### Dashboard editing and savingDirect link to heading(dashboard-editing-and-saving)

In edit mode, select **New Widget** to add a data widget, text, or another available element. Select a widget's edit action to change its query or presentation. Drag a widget by its header to move it, or drag its lower-right handle to resize it.

Select **Save** to persist changes to the title, subtitle, widgets, filters, and layout. Select **Cancel** to leave edit mode. If you have unsaved changes, Harness asks you to confirm before discarding them. Navigation guards also warn you before you leave a page or close a browser tab with unsaved changes.

### Dashboard cloning, tags, and deletionDirect link to heading(dashboard-cloning-tags-and-deletion)

Use the dashboard's three-dot menu on the listing page or the actions menu on an open dashboard:
- **Pin or Unpin:** Add or remove the dashboard from your pinned list.
- **Clone:** Copy the dashboard's widgets, layout, and configuration. The default name is `Copy of {original name}`.
- **Update Tags:** Add existing tags or type a new tag and press Enter.
- **Delete:** Permanently remove the dashboard after confirmation. You cannot undo this action.

### Data export and JSON portabilityDirect link to heading(data-export-and-json-portability)

Select **Copy as JSON** in the dashboard actions menu to copy the current dashboard configuration. You can use this configuration as a backup or as the starting point for **Import from JSON**.

To export dashboard data, open a saved dashboard and select **Export data** in the dashboard actions menu. Enter an export name, select **One-time**, retain the default **CSV** format, and select **Export now**.

For recurring delivery, select **Scheduled**, configure the frequency, day, time, and timezone, enter a PAT, select recipients, and select **Schedule export**. The scheduled export uses the PAT to run on your behalf, so the token must remain valid.

## Widget managementDirect link to heading(widget-management)

Dashboards support four data widget types and static text:

Typical use

**Metric**

A single formatted value with an optional previous-period comparison.

KPIs, totals, rates, and summary statistics.

**Table**

Row-and-column results with pagination, structure, and formatting controls.

Detailed records, logs, lists, and pivot tables.

**Donut**

Proportional categories with a legend and optional center total.

Composition and distribution.

**Cartesian**

Line, dashed line, column, bar, area, or scatter visualization.

Trends, comparisons, and correlations.

**Text**

Static Markdown content without a data query.

Titles, instructions, explanations, and links.

### Widget addition and editingDirect link to heading(widget-addition-and-editing)
1. Open a dashboard in edit mode.
2. Select **New Widget**.
3. Select a widget type.
4. Enter a title and optional subtitle.
5. For a data widget, configure the query in the **Builder** or **Code** tab.
6. Configure the widget's data mapping, formatting, and other settings. Review the live preview.
7. Select **Add Widget**.

To change an existing widget, hover over it in edit mode and select **Edit**. The editor opens with its current configuration. You can also select **Clone** to duplicate the widget or **Delete** to remove it after confirmation.

### Widget configuration modelDirect link to heading(widget-configuration-model)

Every data widget combines the following configuration:

Configuration

Description

Title and subtitle

Labels that explain the widget's purpose.

Data

One or more HQL queries and data source options.

Options

Visualization-specific mappings, formatting, interactions, and time range.

Variables

Named values referenced by the query with `${variableName}` syntax.

A widget can use a single query or multiple named queries. Data source options can exclude global filters for a query or stabilize relative time ranges into five-minute windows to improve caching.

## Widget type referenceDirect link to heading(widget-type-reference)

### Metric widgetsDirect link to heading(metric-widgets)

Use a metric widget for a value that readers need to understand immediately. Map the widget to a query result column, choose its value formatting, and optionally add a unit or alignment.

The **Comparison** settings can show the difference between the selected time window and the preceding window of equal duration. Display the delta as a percentage, an absolute value, or both. You can invert the delta colors for metrics where a decrease is an improvement.

### Table widgetsDirect link to heading(table-widgets)

Use a table for row-level results. Tables support pagination, column ordering, row grouping, pivot tables, and per-column formatting. Use `limit` and `offset` in HQL when you need query-level pagination.

Timestamp columns can use browser-locale, UTC, ISO 8601, or raw formatting. Date display options include time only, time with seconds, date only, month and year, and date with year and time.

### Donut widgetsDirect link to heading(donut-widgets)

Use a donut widget to show how categories contribute to a total. Map one query column to category names and another to values.

You can configure the legend position and font size, tooltips, value sorting, center total, center label and formatting, alignment, and color palette. An optional color column can supply colors for individual slices.

Map `service` to categories and `requests` to values.

### Cartesian widgetsDirect link to heading(cartesian-widgets)

Cartesian widgets support the following visualizations:

Series type

Line

Show a continuous trend.

Dashed line

Distinguish a trend with a dashed stroke.

Column

Compare values across categories with vertical bars.

Bar

Compare values across categories with horizontal bars.

Area

Emphasize magnitude or stacked composition over an axis.

Scatter

Show relationships between two numeric values.

Map an X-axis column and one or more Y-axis columns. You can also configure:
- **Grouped series:** Use grouping columns to split query rows into multiple series.
- **Dual Y-axes:** Map different columns to left and right axes when their scales differ.
- **Stacking:** Accumulate grouped values instead of plotting them independently.
- **Axes and legend:** Control visibility, position, formatting, padding, and labels.
- **Interactions:** Enable range or interval selection where supported.
- **Data point limits:** Control downsampling for dense series.

Map `timestamp` to the X-axis, `requests` to the Y-axis, and `service` to the grouping column.

### Text widgetsDirect link to heading(text-widgets)

Use text widgets for static Markdown content, such as dashboard sections, definitions, runbook links, or interpretation guidance. Text widgets do not run queries and do not count toward the dashboard's non-text widget limit. You can configure font size, text alignment, and an optional link.

## Data queriesDirect link to heading(data-queries)

Harness Query Language \(HQL\) is the pipe-based language that retrieves and shapes widget data. Start with a data source and chain operations with `|`. Use the visual builder for common query patterns or the code editor for the full supported syntax.

### HQL structureDirect link to heading(hql-structure)

The general query structure is:

The `find` clause is required. For example:

This query finds span events, removes spans with a duration of 1000 or less, groups the remaining rows by service, calculates two aggregates, sorts the groups, and returns at most 10 rows.

### Data sourcesDirect link to heading(data-sources)

Source type

Example

`event`

Time-series event data.

`find event span`

`entity`

Entity or resource data.

`find entity service`

Metric data.

`find metric cpu_usage`

`view`

A predefined or custom view.

`find view api_dashboard`

The available sources depend on your Harness account configuration.

### Query operationsDirect link to heading(query-operations)

Operation

`find`

Select a data source or common table expression \(CTE\).

`with`

Define one or more reusable named subqueries.

`with errors as (find event span | filter status = "error")`

`filter`

Keep rows that match boolean expressions.

`| filter duration > 1000`

`select`

Project fields or computed expressions, with optional aliases.

`| select { service, count() as requests }`

`aggregate`

Calculate aggregate expressions with aliases.

`| aggregate { count() as total }`

`group_by`

Group rows by one or more expressions.

`| group_by service`

`having`

Filter groups after aggregation.

`| having requests > 100`

`order_by`

Sort by an expression in ascending or descending order.

`| order_by requests desc`

`limit`

Cap the number of returned rows.

`| limit 50`

`offset`

Skip rows before returning results.

`| offset 100`

`join`

Join another source or CTE with an inner, left, right, or full join.

`| left join entity service svc on span.service_name = svc.name`

`union`

Combine the current results with a named CTE.

`| union errors`

Remove duplicate rows.

`| distinct`

Join conditions can use field equality or a named relationship. CTEs are useful for reusing intermediate results in the main query, a join, or a union.

### Expressions and functionsDirect link to heading(expressions-and-functions)

Use simple or source-qualified field names, such as `duration` or `span.duration`. Use `->` for nested fields, such as `span.attributes->http.status_code`.

HQL supports the following expression types:
- **Comparisons:** `=`, `!=`, `>`, `>=`, `<`, `<=`, and regular-expression matching with `=~`.
- **Collections:** `in`, `!in`, `contains`, and `!contains`.
- **Null and empty checks:** `is null`, `is not null`, `is empty`, and `is not empty`.
- **Boolean logic:** `and`, `or`, and `not`, with parentheses for grouping. `and` has higher precedence than `or`.
- **Arithmetic:** `+`, `-`, `*`, `/`, and `%`.
- **Tuples:** Compare or filter multiple columns as compound values.
- **Conditional expressions:** Use `case when ... then ... else ... end`.
- **Type conversion:** Use `cast(<expression> as <type>)` for string, integer, long, double, boolean, and timestamp targets and their supported aliases.
- **Intervals:** Use `interval <integer> <unit>` for timestamp arithmetic, such as `now() - interval 7 days`.

The following function groups are available:

Category

Functions

Aggregation

`count`, `sum`, `avg`, `min`, `max`, `distinct_count`, `stddev`, `variance`, `percentile`, `median`, `p50`, `p95`, `p99`

Time

`now`, `ago`, `date_trunc`

String

`concat`, `substring`, `lower`, `upper`

Math

`abs`, `round`, `floor`, `ceiling`

Array and map

`array_any_match` for element-level predicates

`ago` accepts seconds \(`s`\), minutes \(`m`\), hours \(`h`\), days \(`d`\), weeks \(`w`\), and months \(`M`\). For example:

### Query variablesDirect link to heading(query-variables)

Reference a variable with `${variableName}` syntax:

Define reusable values at the widget level or generate them from dashboard filters. When variables share a name, the priority order from highest to lowest is:
1. Variables generated from all global filters together.
2. Variables generated by an individual filter.
3. Widget-level variables.

A global time range can generate `${timeRangeFilter}`, which contains a complete filter expression. A custom query applies it only where you reference it:

If no global time range supplies this variable, the widget's own time range can provide it.

### Reserved time variablesDirect link to heading(reserved-time-variables)

The dashboard runtime binds these epoch-millisecond variables when a widget has a time field and a resolvable range:

Value

`${start_time}`

Start of the selected time window.

`${end_time}`

End of the selected time window.

`${prev_start_time}`

Start of the equally sized window immediately before the selected window.

Do not reuse these names for custom filter variables. Cast a variable to match the time column when needed:

For a single-value trend, use the metric widget's **Show Delta** option instead of writing a second query. To compare both periods in one result, reference `${prev_start_time}` in the outer filter so the query includes previous-period rows:

### Query editorsDirect link to heading(query-editors)

The widget editor provides two complementary query experiences:

Editor

Capabilities

**Builder**

Select sources and columns, apply aggregation and time granularity, create nested AND/OR filters, add aggregate filters, sort results, and set a limit.

**Code**

Write and format HQL directly, define variables, run and reset the query, and review inline validation errors.

Use **Add Table Calculation** in the builder to project a named HQL formula, such as a ratio based on other selection aliases. Table calculations belong to the query selection; they are not widget variables and cannot be referenced as `${name}` in filters.

Switching from **Builder** to **Code** preserves and formats the query. Switching back is possible only when the builder can represent the query. Use **Code** for CTEs, unions, distinct results, offsets, query variables, and unsupported expressions. Equality joins are available in the builder only in environments where the choose-data experience supports them.

## Filter configurationDirect link to heading(filter-configuration)

Filters narrow dashboard data without requiring a separate query for every view. You can configure dashboard-level field filters, query-level conditions, and widget or global time ranges.

### Dashboard field filtersDirect link to heading(dashboard-field-filters)

The filter bar below the dashboard header applies configured filters to compatible widgets. Dashboard filters support these input types:

Type

Behavior

Choose one value.

One service, owner, or environment.

Multi-select

Choose one or more values.

Several services, regions, or teams.

Enter free text.

A trace ID, name, or error fragment.

When you add a filter, select a data source and field, configure the display name and input type, and choose the widgets and field mappings to which it applies. An empty filter does not restrict results.

You can link compatible filters so one selection drives another filter's available values. You can also invert a filter to exclude the selected values.

### List and map field filtersDirect link to heading(list-and-map-field-filters)

List and map fields require schema facet metadata before they appear as supported filter fields:
- **List fields:** The schema must provide a values view and an HQL expression template. Dashboard-to-widget mappings require compatible list element types.
- **Map fields:** The schema must provide a values view, key and value fields, and an HQL expression template. Select a map key before selecting values. Changing the key clears the selected values.

List and map filters support `in` and `!in`. Harness substitutes the selected values into the schema's expression template rather than emitting a direct `field in [...]` condition. For example, an eligible field can use `array_any_match` to test each element:

Two filters can target the same map field with different keys. Their display names include the key so you can distinguish them.

### Time rangesDirect link to heading(time-ranges)

A widget time range combines a time field with a relative or fixed value. The widget editor provides **Last 1 Day**, **Last 7 Days**, **Last 1 Month**, **Last 3 Months**, and a custom fixed-date range. If the time field is **None**, the selected range is not applied to the query.

Relative configuration values use a number and unit:

Meaning

`30m`

Last 30 minutes.

`1h`

Last hour.

`24h` or `1d`

Last 24 hours.

`7d` or `1w`

Last seven days.

`30d`

Last 30 days.

`6M`

Last six months.

`1Y`

Last year.

A fixed range uses start and end epoch milliseconds:

A global time range takes priority over a widget time range. For `${timeRangeFilter}`, the priority order is:
1. Custom variables from the global time range filter.
2. The global time range filter's default expression.
3. The widget's own time range.

### Global field filtersDirect link to heading(global-field-filters)

Applications that embed a dashboard can also supply global field filters. These filters specify a field, operator, and value, and can be restricted to selected data sources. Optional schema validation applies the filter only where the field exists.

Global filters can generate query variables. Use these variables to combine filter values with custom HQL without hardcoding environment-specific values.

## Value formattingDirect link to heading(value-formatting)

Metric values, donut totals, table columns, and chart axes can use formatting appropriate to their data.

### Numeric and date valuesDirect link to heading(numeric-and-date-values)

Value type

Auto

Detect the number format and apply scaling.

`1234` becomes `1.23K`.

Integer

Display a whole number with optional scaling.

`1234` becomes `1K`.

Decimal

Display a configurable number of decimal places.

`1234.5678` becomes `1,234.57`.

Percentage

Append a percent sign.

`99.5` becomes `99.5%`.

Duration

Convert a duration to a readable time value.

`3661000` milliseconds becomes `1h 1m 1s`.

File size

Convert bytes to a readable file size.

`1048576` becomes `1 MB`.

Currency

Format a number with a currency code and display convention.

`1234.5` becomes `$1,234.50` for USD.

Ordinal

Add an ordinal suffix.

`1` becomes `1st`.

Date

Format an epoch timestamp as a date.

`1704067200000` becomes `Jan 1, 2024`.

Raw

Display the unformatted value.

`1234.5678` remains `1234.5678`.

Decimal settings accept up to 10 decimal places. Duration, file-size, currency, number, and date types expose additional options for units, notation, locale, or display style.

### Table timestampsDirect link to heading(table-timestamps)

Table columns support both timestamp interpretation and date presentation. Choose **Locale**, **UTC**, **ISO**, or **Raw** for the timestamp format, then choose a presentation such as:
- Time only or time with seconds.
- Date only or month and day only.
- Month and year.
- Date with year and time.
- Date and time with seconds.

## Layout and organizationDirect link to heading(layout-and-organization)

Dashboards use a 12-column grid. In edit mode, drag a widget by its header to reposition it or drag its lower-right handle to resize it. Widgets snap to the grid and move to avoid overlap. Select **Auto-Arrange** in the dashboard actions menu to compact the layout.

### Grid coordinatesDirect link to heading(grid-coordinates)

Property

Range

`x`

Zero-based horizontal position.

0–11

`y`

Zero-based vertical position.

0 or greater

`w`

Width in grid columns.

1–12

`h`

Height in grid rows.

1–20 for most widgets

The default grid row height is 48 pixels. The dashboard allows up to 24 top-level non-text widgets by default; text widgets are excluded from this limit.

### Widget size constraintsDirect link to heading(widget-size-constraints)

New widgets have the following defaults and limits:

Default width

Default height

Minimum width

Minimum height

3 columns

3 rows

2 columns

4 rows

1 column

1 row

12 columns

Most widgets can use the full 12-column width and up to 20 rows. Text widgets can use up to six rows.

## AI assistanceDirect link to heading(ai-assistance)

When AI features are available in your Harness environment, you can describe the information you want to visualize in natural language. Harness AI can generate a dashboard configuration with widgets and queries, suggest widget configurations, and show a preview before you save the result.

Review generated queries, field mappings, filters, and time ranges before saving. AI generation accelerates dashboard setup, but the underlying data source and visualization still need to match your intent.

Go to [AI-assisted dashboards](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/ai-assisted-dashboard.md) for the complete workflow.

## Best practicesDirect link to heading(best-practices)

### Dashboard designDirect link to heading(dashboard-design)
- Focus each dashboard on one audience, service, or operational question.
- Use descriptive dashboard and widget titles that identify the measured data and time context.
- Aim for 6–12 widgets when possible. Large dashboards take longer to load and are harder to scan.
- Place related metrics together and position the most important indicators near the top.
- Add text to explain thresholds, calculations, or recommended responses.

### Widget selectionDirect link to heading(widget-selection)
- Use **Metric** for key numbers.
- Use **Donut** for category proportions, not precise comparisons between many similar values.
- Use **Line** or **Area** for trends and **Column** or **Bar** for category comparisons.
- Use **Scatter** to investigate correlations.
- Use **Table** when readers need detailed rows rather than only a summary.

### Query performanceDirect link to heading(query-performance)
- Place selective `filter` operations early to reduce the rows processed by later operations.
- Use a time range to avoid unbounded queries.
- Apply `limit` to large result sets, especially tables.
- Aggregate and group data instead of returning unnecessary row-level detail.
- Use time-range stabilization when exact-second boundaries are unnecessary and cache reuse is beneficial.

### OrganizationDirect link to heading(organization)
- Tag dashboards by team, service, module, or environment.
- Pin dashboards that you open frequently.
- Clone an existing dashboard instead of recreating a similar configuration.
- Use JSON export and import for configuration portability and review.

## TroubleshootingDirect link to heading(troubleshooting)

Issue

Resolution

A widget shows no data.

Run the query in **Code**, verify the source and field names, widen the time range, and check whether dashboard or query filters exclude every row.

A query returns an error.

Review inline validation, confirm field names against the schema, check aggregation and grouping, and define every referenced variable.

A dashboard filter does not affect a widget.

Verify that the filter applies to that widget and maps to a compatible data source field. For list and map fields, confirm the required facet metadata and element types.

A time range has no effect.

Select a time field other than **None**. In a custom query, reference `${timeRangeFilter}` or the reserved time variables where required.

A previous-period value is empty.

Reference `${prev_start_time}` in the outer query filter so previous-period rows are included, or use the metric widget's **Show Delta** option.

A query does not open in the builder.

Continue in **Code**. CTEs, unions, offsets, variables, and some advanced expressions cannot be represented by the builder.

A widget cannot be added or cloned.

Check whether the dashboard has reached its 24-widget default limit for non-text widgets. Remove unused widgets or use a text widget for static content.

Widgets overlap or are difficult to read.

Resize widgets within their type-specific constraints, reposition them, or select **Auto-Arrange**.

The dashboard does not load.

Confirm network connectivity and access to the dashboard's account, then refresh the page.

## Next stepsDirect link to heading(next-steps)
- Go to [Create a dashboard](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/create-dashboard.md) for a focused dashboard setup walkthrough.
- Go to [Create widgets](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/create-widgets.md) for widget-specific configuration steps.
- Go to [Harness Query Language](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/harness-query-language.md) for the complete query syntax reference.
- Go to [AI-assisted dashboards](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/ai-assisted-dashboard.md) to generate dashboards and widgets with Harness AI.

| [Previous Overview](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/overview.md) | [Next AI-assisted dashboards](../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-standard/ai-assisted-dashboard.md) |

Last updated 19 hours ago

Was this helpful?
```
find event span
| select { count() as total_requests }
```
```
find event span
| select { service, count() as requests, avg(duration) as avg_latency }
| group_by service
| order_by requests desc
| limit 50
```
```
find event span
| select { service, count() as requests }
| group_by service
```
```
find event span
| select { timestamp, service, count() as requests }
| group_by timestamp, service
```
```
[with ...] find <source> <type> [alias] [| operation]...
```
```
find event span
| filter span.duration > 1000
| group_by span.service_name
| aggregate { count() as request_count, avg(span.duration) as avg_duration }
| order_by request_count desc
| limit 10
```
```
find event span
| filter span.start_time > ago(24h)
| group_by date_trunc("hour", span.start_time)
| aggregate { count() as requests }
```
```
find event span
| filter project = ${projectName}
| select { * }
| limit ${limit}
```
```
find event span
| filter ${timeRangeFilter}
| select { * }
```
```
find event span
| filter timestamp >= cast(${start_time} as timestamp),
     timestamp <= cast(${end_time} as timestamp)
| select { * }
```
```
find view "ccm:unified" v
| filter v.ts >= cast(${prev_start_time} as timestamp),
     v.ts <= cast(${end_time} as timestamp)
| group_by v.product
| select {
  v.product as service,
  sum(case when v.ts >= cast(${start_time} as timestamp) then v.cost else null end) as cost_this_period,
  sum(case when v.ts < cast(${start_time} as timestamp) then v.cost else null end) as cost_previous_period
 }
```
```
| filter array_any_match(labels as labels_elem, labels_elem.key = "env" AND labels_elem.value in ["prod"])
```
```
1704067200000-1706659200000
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Dashboards bring query results, visualizations, text, and filters into one configurable view. Use dashboards to monitor deployments, builds, costs, services, and other Harness data without switching between tools.

This guide covers dashboard management, widget configuration, Harness Query Language \(HQL\), filter behavior, value formatting, layout controls, and troubleshooting.

Dashboards is currently rolling out to the Prod0 environment \(`accounts.harness.io`\) only. If your account is hosted in another cluster, this feature is not yet available. Go to [Harness cluster hostnames](../../../../harness-platform/use-harness-platform/references/allowlist-harness-domains-and-ips.md) to identify the cluster your account runs in.