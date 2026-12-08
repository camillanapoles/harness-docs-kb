---
title: "metric-sources"
path: /feature-management-experimentation/use-fme/warehouse-native-experimentation/setup/metric-sources.md
depth: 4
in_degree: 0
out_degree: 4
images_b64: 0
---
### Required columnsDirect link to heading(required-columns)

These fields are mandatory. Without them, Harness FME cannot define and calculate metrics.

Every Metric Source table must include the following columns:

**Column**

**Type**

**Description**

**Unique Key**

`STRING`

Unique identifier for the unit of randomization \(e.g., `user_id`, `account_id`, or custom key\). Must align with the key in the Assignment Source.

**Event Timestamp**

`DATETIME` / `TIMESTAMP`

The time the event occurred. Must be provided in epoch milliseconds or UTC format \(e.g. `1714953600000` or `2026-05-05T00:00:00Z`\).

Must align with the timestamp format used in the [Assignment Source](../../../../feature-management-experimentation/use-fme/warehouse-native-experimentation/setup/assignment-sources.md) for accurate joins and analysis.

**Event Name**

The type of event \(e.g., `purchase`, `page_view`, `add_to_cart`\).

### Recommended columnsDirect link to heading(recommended-columns)

While not required, these fields make debugging, filtering, and governance more efficient.

**Event Value**

`FLOAT` / `INTEGER`

For metrics like revenue or page load time. Examples: order amount in USD, page load time in seconds. Required for aggregation in average and sum metrics.

**Properties \(flattened\)**

Useful for filtering metrics \(e.g., `country`, `device_type`, `plan_tier`\).

**Environment ID**

Separate prod/staging data when the same event schema is used. When configuring a Metric Source in FME, you can map column values to a Harness environment or hard-code a single environment. Metrics automatically filter by the experiment’s environment.

**Traffic Type**

Distinguishes the unit type \(e.g., `user`, `account`, `anonymous`\). Align with Assignment Sources when experiments randomize on different units.

### Common raw table schemasDirect link to heading(common-raw-table-schemas)

#### Web/App Analytics Event LogsDirect link to heading(webapp-analytics-event-logs)

**Example Raw Schema**

**Transformations**

`user_id`
`event_name`
`event_time`
`properties (JSON)`

• Flatten properties into columns for key attributes used in metrics \(e.g., `properties.amount` → `event_value`, `properties.tier` → `plan_type`\).
• Standardize `event_time` → `event_timestamp`.
• Ensure event names are consistent \(`purchase` vs `checkout_completed`\).

#### E-commerce Transaction LogsDirect link to heading(e-commerce-transaction-logs)

`user_id`
`order_id`
`order_time`
`order_amount`
`order_status`

• Map `order_time` → `event_timestamp`.
• Set `event_name = 'purchase'`.
• Use `order_amount` as `event_value`.
• Filter only completed/valid orders \(`order_status = 'completed'`\).

#### Custom Business Event TablesDirect link to heading(custom-business-event-tables)

`account_id`
`metric_type`
`metric_value`
`created_at`

• Map `account_id` → `key`.
• Map `metric_type` → `event_name`.
• Standardize `metric_value` → `event_value`.

### Prepare your metric tableDirect link to heading(prepare-your-metric-table)

Follow these best practices for preparing your metric table in your data warehouse.
- **Consistency with Assignment Source**: Use the same key \(`user_id`, `account_id`\) in both tables. This is critical for joining exposures to outcomes.
- **De-duplication**: Remove duplicate event logs, which is common in streaming pipelines. Define uniqueness as \(`user_id`, `event_name`, `event_timestamp`, `value`\) when possible.
- **Timestamp Format**: `event_timestamp` must be in epoch milliseconds or UTC \(ISO 8601\).
- **Use UTC Consistently**: Always store `event_timestamp` in UTC.
- **Flatten Properties Early**: JSON blobs are flexible but slow in downstream queries. Extract only the fields needed for metrics \(e.g., `amount`, `plan_tier`, `country`\).
- **Event Naming Conventions**: Standardize event names across products and teams. Avoid mixing singular and plural \(for example: `purchase` vs `purchases`\).
- **Partitioning and Indexing**: Partition large tables by `DATE(event_timestamp)`. Cluster or index by `user_id` or `event_name` for efficient joins with Assignment Sources.
- **Value Handling**: Handle nulls carefully—exclude them or treat them as `0`, depending on the metric's intent. Ensure numeric fields \(for example, `event_value`\) use consistent units \(for example, always USD, not mixed currencies\).

### Example prepared table schemaDirect link to heading(example-prepared-table-schema)

**Notes**

`user_id`

Required

`TIMESTAMP`

`FLOAT`

Required for average and sum metric types

`any_custom_field`

`STRING` / `BOOLEAN` / `NUMERIC`

Optional \(flattened from properties\)

Recommended

Optional

Once your Metric Source tables are prepared and validated, see [Setting Up an Metric Source](../../../../feature-management-experimentation/use-fme/warehouse-native-experimentation/setup/index.md) to connect them in Harness FME.

| [Previous Prepare Assignment Source Tables](../../../../feature-management-experimentation/use-fme/warehouse-native-experimentation/setup/assignment-sources.md) | [Next Configure Assignment Sources](../../../../feature-management-experimentation/use-fme/warehouse-native-experimentation/setup/configure-assignments.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

To prepare a [Metric Source](../../../../feature-management-experimentation/use-fme/warehouse-native-experimentation/setup/configure-metrics.md) for Warehouse Native Experimentation, transform your raw event logs into a clean, standardized table that serves as the foundation for calculating metrics.

This page describes the required fields, recommended fields, and best practices for preparing your metric source tables.