---
title: "metrics"
path: /feature-management-experimentation/use-fme/warehouse-native-experimentation/setup/metrics.md
depth: 4
in_degree: 1
out_degree: 3
images_b64: 0
---
### SetupDirect link to heading(setup)

To create a metric in Harness FME, navigate to **Metrics** in the navigation menu and click **Create metric**.

Then, configure the following components in the side panel:
- **General Details**: Set the metric name, owners, description, and category.
- **Metric Source and Events**: Choose where the data comes from and which events are included.
- **Calculation Logic**: Define how the metric is measured and what type of change indicates success.

Once configured, metric definitions form a trusted, reusable library of success measures. Analysts and experiment owners can apply them across experiments to ensure consistent, aligned reporting on what success means to your business.

#### General detailsDirect link to heading(general-details)

Enter the general details:
1. Enter a clear, descriptive name such as `Count of Pricing Page Views` or `Average Page Load Time` in the **Name** field.
2. Assign one or more stakeholders responsible for the metric in the **Owners** dropdown menu. Owners help maintain accountability, serve as points of contact for other teams, and are notified if a metric alert policy is fired.
3. Optionally, add tags to help organize metrics by team, product area, or business goal in the **Tags** field.
4. Optionally, add an explanation of what the metric measures in the **Description** field. For example, `This metric measures the average cart value of users who complete a purchase`.
5. Assign a category in the **Metric category** dropdown menu for easier organization. You can also mark a metric as a **Guardrail Metric**.
[Guardrail metrics](../../../../feature-management-experimentation/use-fme/experimentation/metrics/categories/index.md) are automatically included in all experiments and represent critical system or user health indicators that you always want to monitor, such as latency, error rates, churn, or customer satisfaction. These help ensure that while you are optimizing for your primary success metric, you are not unintentionally degrading key performance or user experience.

#### Metric source and eventsDirect link to heading(metric-source-and-events)

Define the metric source and events:
1. Select a **Metric source** that contains the event data to measure. This determines which dataset the calculation uses.
2. Choose the level of aggregation \(such as `user`, `account`, or `session`\) in the **Select traffic type** dropdown menu to ensure the metric attributes events correctly.
3. Select one or more events from the metric source that define the behavior being measured \(for example, `purchase`, `page_view`, or `sign_up`\) in the **Events** dropdown menu.

#### Calculation logicDirect link to heading(calculation-logic)

Define the calculation logic:
1. Specify whether the metric should increase \(e.g. conversion rate, revenue\) or decrease \(e.g. latency, error rate\) to indicate success in the **Select desired impact** dropdown menu.
2. Choose how the metric is calculated in the **Measure as** dropdown menu. Harness FME supports multiple aggregation types:
Measure As
Description
Example Use Cases
**Count of events per user**
Counts how many times each user triggered the event.
`# of searches per user`, `# of purchases per user`
**Average of event values per user**
Averages a numeric property from events per user.
`Average purchase amount`, `Average session time`
**Sum of event values per user**
Sums a numeric property from events per user.
`Total spend per user`, `Total minutes streamed`
3. Select an event type in the **Events** dropdown menu. The dropdown lists event names captured in your metric source from the last 90 days to improve performance. You can also type a custom event name if it is not listed.
4. Optionally, click **\+ Add new filter** to narrow the events included in the metric. Select a custom field you defined in your metric source from the dropdown menu, choose an operator \(such as `equals`, `not equal to`, `greater than`, `less than`, or `between`\), and set the value for the filter.
Filters can help you focus metrics on a specific subset of events or users. For example, `purchase_amount less than 500` includes only events where the numeric value is less than 500, which can help cap outlier values when analyzing purchasing behavior.
5. Click **Create** to save the metric.

### Manage metricsDirect link to heading(manage-metrics)

Once created, metrics become shared, reusable definitions that teams can reference across experiments. Managing metrics effectively ensures consistent measurement and a reliable source of truth for your organization.
- **Edit**: Update a metric's definition, owners, tags, or calculation logic if business rules change.
**NOTE**
Editing a metric updates it everywhere it is used. Review dependencies carefully before making changes.
- **Delete**: Remove outdated or unused metrics to keep your library organized. Only delete metrics that are no longer relevant or used in active experiments.
- **Discoverability**: Use tags, owners, and categories to make metrics easy to find, filter, and trust. Clear ownership and tagging help teams locate reliable definitions quickly.

### TroubleshootingDirect link to heading(troubleshooting)

If a metric does not appear or behaves unexpectedly:

Metric Not Appearing in Experiment Setup

Ensure you have clicked **Create** and that the metric includes a valid source and event mapping.

Incorrect Aggregation

Double-check your **Measure As** setting \(for example, `Count`, `Average`, or `Sum`\).

Event Mismatch

Verify that the selected event name exists in the chosen **Metric Source** and is mapped correctly.

Impact Direction Confusion

Confirm that **Increase** is used for positive outcomes \(like conversion or revenue\) and **Decrease** for negative ones \(like latency or error rate\).

| [Previous Configure Metric Sources](../../../../feature-management-experimentation/use-fme/warehouse-native-experimentation/setup/configure-metrics.md) | [Next Create an Experiment](../../../../feature-management-experimentation/use-fme/warehouse-native-experimentation/setup/experiments.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page explains how to create, manage, and troubleshoot metric definitions for Warehouse Native Experimentation in Harness FME. A metric specifies how success is measured in an experiment by associating a metric source to business logic \(i.e. an event type, aggregation method, or impact direction\) so your team can consistently measure outcomes.