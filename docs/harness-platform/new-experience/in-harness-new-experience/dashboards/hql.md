---
title: "hql"
path: /harness-platform/new-experience/in-harness-new-experience/dashboards/hql.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
### Data sourcesDirect link to heading(data-sources)

HQL supports four types of data sources. Type identifiers can be unquoted for simple names or quoted for names with special characters \(like colons\).

Source Type

Description

Examples

`event`

Time-series and log data

Spans, logs, cost events, clickstream

`entity`

Business objects and transactional data

Pipeline executions, artifacts, API entities

`metric`

Aggregated and analytical data

Aggregated cost metrics, performance metrics

`view`

Virtual tables that expand to CTEs at query time

Custom views like `successful_pipelines`

```
-- Unquoted identifier
find event span

-- Quoted identifier with special characters
find event "ccm:unified_table"

-- Entity type
find entity "pipeline:pipeline_execution"

-- Metric type
find metric "ccm:cost_metrics"
```
#### Table aliasesDirect link to heading(table-aliases)

Assign aliases to data sources for use in joins and field references.
* * *

### OperationsDirect link to heading(operations)

Operations are chained using the pipe \(`|`\) operator. Each operation transforms the result of the previous one.

#### FilterDirect link to heading(filter)

Filters rows based on conditions. Supports equality, comparison, pattern matching, membership, string containment, and null checks.

Operator

`=`, `!=`

Equality / Inequality

`>`, `>=`, `<`, `<=`

`=~`

Pattern matching \(regex\)

`in`, `!in`

Membership

`contains`, `!contains`

String containment

`is null`, `is not null`

Null checks

`is empty`, `is not empty`

Empty checks

`and`, `or`

Logical operators \(`and` has higher precedence\)

#### SelectDirect link to heading(select)

Selects specific fields or expressions. Use `->` for nested field access.

#### Group byDirect link to heading(group-by)

Groups rows by specified expressions. All non-aggregated fields in `select` must be included in `group_by`.

#### AggregateDirect link to heading(aggregate)

Performs second-order aggregations \(aggregations on already aggregated data\).

#### Order by, limit, offset, distinctDirect link to heading(order-by-limit-offset-distinct)
* * *

### FunctionsDirect link to heading(functions)

#### Aggregation functionsDirect link to heading(aggregation-functions)

Function

`count()`

Count of rows

`count(expr)`

Count of non-null values

`sum(expr)`

Sum of values

`avg(expr)`

Average of values

`min(expr)`

Minimum value

`max(expr)`

Maximum value

`approx_count_distinct(expr)`

Approximate distinct count

#### String functionsDirect link to heading(string-functions)

`lower(str)`

Convert to lowercase

`upper(str)`

Convert to uppercase

`trim(str)`

Remove leading/trailing whitespace

`concat(a, b, ...)`

Concatenate strings

`substr(str, start, len)`

Substring extraction

`length(str)`

String length

`replace(str, from, to)`

Replace occurrences

#### Math functionsDirect link to heading(math-functions)

`abs(n)`

Absolute value

`round(n, d)`

Round to `d` decimal places

`floor(n)`

Round down

`ceil(n)`

Round up

`mod(n, m)`

Modulo

`sqrt(n)`

Square root

`pow(n, e)`

Raise to power

#### Time functionsDirect link to heading(time-functions)

`now()`

Current timestamp

`ago(duration)`

Timestamp relative to now \(e.g., `ago(30d)`, `ago(1h)`\)

`date_trunc(unit, ts)`

Truncate timestamp to unit \(`'day'`, `'hour'`, `'week'`, `'month'`\)

`date_diff(unit, a, b)`

Difference between two timestamps

`to_timestamp(expr)`

Cast to timestamp

`extract(field from ts)`

Extract field from timestamp \(year, month, day, etc.\)

#### Conditional expressions \(CASE WHEN\)Direct link to heading(conditional-expressions-case-when)

#### Cast and interval expressionsDirect link to heading(cast-and-interval-expressions)
* * *

### Common table expressions \(CTEs\)Direct link to heading(common-table-expressions-ctes)

CTEs let you define named subqueries that can be referenced in the main query. They are useful for breaking down complex queries, reusing subqueries, and improving readability. CTEs cannot be nested \(no CTEs inside CTE definitions\).
* * *

### JoinsDirect link to heading(joins)

HQL supports joining CTEs or direct data sources with `inner` \(default\), `left`, `right`, and `full` join types.
* * *

### ExamplesDirect link to heading(examples)

#### Cost analysis by regionDirect link to heading(cost-analysis-by-region)

#### Pipeline execution statisticsDirect link to heading(pipeline-execution-statistics)

#### Top API endpoints by latencyDirect link to heading(top-api-endpoints-by-latency)

#### Conditional aggregation \(success rate\)Direct link to heading(conditional-aggregation-success-rate)

#### Nested field accessDirect link to heading(nested-field-access)

#### Time-series analysisDirect link to heading(time-series-analysis)

#### Error rate with CTEsDirect link to heading(error-rate-with-ctes)
* * *

### Best practicesDirect link to heading(best-practices)

#### 1. Use aliases for clarityDirect link to heading(id-1-use-aliases-for-clarity)

#### 2. Filter earlyDirect link to heading(id-2-filter-early)

Apply filters as early as possible to reduce data processing.

#### 3. Use CTEs for complex queriesDirect link to heading(id-3-use-ctes-for-complex-queries)

#### 4. Group by all non-aggregated fieldsDirect link to heading(id-4-group-by-all-non-aggregated-fields)

All fields in `select` that are not wrapped in an aggregation function must appear in `group_by`.

#### 5. Quote type identifiers with special charactersDirect link to heading(id-5-quote-type-identifiers-with-special-characters)

#### 6. Always limit result setsDirect link to heading(id-6-always-limit-result-sets)

Use `limit` for queries that might return large result sets to avoid performance issues.
* * *

### ReferenceDirect link to heading(reference)

#### Operation precedenceDirect link to heading(operation-precedence)

Operations are applied in the order they appear in the query.

Order

Operation

1

`find` \(data source\)

2

`filter`

3

`select`

4

`group_by`

5

`aggregate`

6

`order_by`

7

`limit` / `offset`

#### Expression precedenceDirect link to heading(expression-precedence)

Priority

1 \(highest\)

Parentheses `()`

Multiplicative `*` `/` `%`

Additive `+` `-`

Comparison `=` `!=` `>` `>=` `<` `<=`

Logical `AND`

6 \(lowest\)

Logical `OR`

#### Data type mappingDirect link to heading(data-type-mapping)

HQL Type

PostgreSQL

StarRocks

`string`

`VARCHAR` / `TEXT`

`VARCHAR`

`int`

`INTEGER`

`long`

`BIGINT`

`double`

`DOUBLE PRECISION`

`bool`

`BOOLEAN`

`timestamp`

`DATETIME`

#### Reserved keywordsDirect link to heading(reserved-keywords)

The following keywords are reserved but can be used as field names in qualified references \(e.g., `alias.select`\).

`find`, `filter`, `select`, `group_by`, `aggregate`, `order_by`, `limit`, `offset`, `distinct`, `join`, `left`, `right`, `inner`, `full`, `on`, `with`, `as`, `and`, `or`, `not`, `in`, `is`, `null`, `true`, `false`, `case`, `when`, `then`, `else`, `end`, `cast`, `asc`, `desc`, `contains`, `by`

**SQL DIALECT TRANSLATION**

HQL queries are automatically translated to the appropriate SQL dialect based on the data source: **StarRocks** \(MySQL-compatible\), **AlloyDB** \(PostgreSQL-compatible\), **PostgreSQL**, **BigQuery**, and **MySQL**. The query engine selects the correct dialect automatically.

| [Previous Dashboards](../../../../harness-platform/new-experience/in-harness-new-experience/dashboards.md) | [Next CLI](../../../../harness-platform/new-experience/harness-cli/cli.md) |

Last updated 5 days ago

Was this helpful?
```
find entity "pipeline:pipeline_execution" p
| filter p.status = "FAILED"

find event "ccm:unified_table" t
| select { t.region, sum(t.cost) as total }
| group_by t.region
```
```
-- Basic equality
find event "ccm:unified_table"
| filter region = "us-east-1"

-- Date range
find entity "pipeline:pipeline_execution"
| filter start_time >= ago(30d)

-- OR conditions
find event span
| filter span_kind = "internal" or span_kind = "server"

-- IN operator
find entity artifact
| filter tag in ["v1.0", "v1.1", "v2.0"]

-- NULL checks
find entity api
| filter description is not null

-- String contains
find event logs
| filter message contains "error"

-- Comparison with AND
find event "ccm:unified_table"
| filter cost > 100 and region = "us-west-1"
```
```
find entity "pipeline:pipeline_execution"
| select { pipeline_id, status, start_time }

-- With expressions and aliases
find event "ccm:unified_table"
| select {
  region,
  sum(cost) as total_cost,
  count() as record_count
 }

-- Nested field access
find entity event e
| select { e.tags->env, e.user->profile->name }
```
```
find event "ccm:unified_table"
| select { region, cloudProvider, sum(cost) as total_cost }
| group_by region, cloudProvider
```
```
find entity "pipeline:pipeline_execution"
| select { status, count() as count }
| group_by status
| aggregate { sum(count) as total }
```
```
find entity "pipeline:pipeline_execution"
| filter start_time >= ago(7d)
| select { pipeline_id, status, start_time }
| order_by start_time desc
| limit 100
| offset 20

-- Distinct values
find event span
| select { service_name }
| distinct
| order_by service_name asc
```
```
find event "ccm:unified_table"
| filter startTime >= ago(30d)
| select {
  date_trunc('day', startTime) as day,
  sum(cost) as daily_cost
 }
| group_by date_trunc('day', startTime)
```
```
find entity "pipeline:pipeline_execution"
| select {
  pipeline_id,
  case
   when status = "SUCCESS" then "passed"
   when status = "FAILED" then "failed"
   else "other"
  end as result
 }

-- Inline conditional aggregation
find entity "pipeline:pipeline_execution"
| filter start_time >= ago(30d)
| select {
  pipeline_id,
  count() as total,
  sum(case when is_successful = true then 1 else 0 end) as successes,
  case
   when count() > 0
    then (sum(case when is_successful = true then 1 else 0 end) * 100.0 / count())
   else 0
  end as success_rate
 }
| group_by pipeline_id
```
```
-- Cast
find event "ccm:unified_table"
| select { cast(cost as double) as cost_float }

-- Interval arithmetic
find entity "pipeline:pipeline_execution"
| filter start_time >= now() - interval '7' day
```
```
with high_duration_spans as (
 find event span
 | filter duration > 1000
),
error_logs as (
 find event log l
 | filter l.level = "ERROR"
)
find high_duration_spans
| select { id, duration }
```
```
-- CTE with full operations
with recent_failures as (
 find entity "pipeline:pipeline_execution"
 | filter is_failed = true
 | filter start_time >= ago(7d)
 | select { pipeline_id, error_message }
 | order_by start_time desc
 | limit 100
)
find recent_failures
| select { pipeline_id, count() as failure_count }
| group_by pipeline_id
```
```
with recent_pipelines as (
 find entity "pipeline:pipeline_execution"
 | filter start_time >= ago(30d)
)
find entity artifact a
| left join recent_pipelines rp on a.pipeline_id = rp.pipeline_id
| select { a.id, rp.status }

-- Multiple join conditions
find entity "pipeline:pipeline_execution" p
| join entity artifact a on p.artifact_id = a.id and p.account_id = a.account_id
| select { p.pipeline_id, a.tag }

-- Complex join with multiple CTEs
with pipeline_exec as (
 find entity "pipeline:pipeline_execution" pes
 | filter pes.is_deleted = false
 | filter pes.start_time >= ago(30d)
),
artifact_scans as (
 find entity "sto:scan" s
 | filter s.status = "ACTIVE"
)
find pipeline_exec
| join artifact_scans on pipeline_exec.pipeline_id = artifact_scans.pipeline_id
| select {
  pipeline_exec.pipeline_id,
  pipeline_exec.status,
  artifact_scans.scan_id,
  artifact_scans.scan_type
 }
| order_by pipeline_exec.start_time desc
```
```
find event "ccm:unified_table"
| filter startTime >= ago(30d)
| select {
  region,
  cloudProvider,
  sum(awsBlendedCost) as total_cost,
  count() as record_count
 }
| group_by region, cloudProvider
| order_by total_cost desc
| limit 20
```
```
find entity "pipeline:pipeline_execution"
| filter start_time >= ago(30d)
| select {
  date_trunc('day', start_time) as day,
  status,
  count() as execution_count,
  count(case when is_successful = true then 1 end) as successful_count
 }
| group_by date_trunc('day', start_time), status
| order_by day desc, execution_count desc
```
```
find event span
| filter span_kind = "server"
| filter startTime >= ago(24h)
| select {
  name as endpoint,
  avg(duration) as avg_latency_ms,
  max(duration) as max_latency_ms,
  count() as request_count
 }
| group_by name
| order_by avg_latency_ms desc
| limit 20
```
```
find entity "pipeline:pipeline_execution"
| filter start_time >= ago(30d)
| select {
  pipeline_id,
  count() as total,
  case
   when count() > 0
    then (sum(is_successful) * 100.0 / count())
   else 0
  end as success_rate
 }
| group_by pipeline_id
| order_by success_rate asc
```
```
find entity event e
| select {
  e.tags->env,
  e.metadata->labels->app,
  e.user->profile->name
 }
| filter e.metadata->tags->env = "production"
| limit 100
```
```
find event "ccm:unified_table"
| filter startTime >= ago(90d)
| select {
  date_trunc('week', startTime) as week,
  cloudProvider,
  sum(awsBlendedCost) as weekly_cost,
  avg(awsBlendedCost) as avg_daily_cost
 }
| group_by date_trunc('week', startTime), cloudProvider
| order_by week desc, weekly_cost desc
```
```
with error_events as (
 find event logs
 | filter level = "ERROR"
 | filter timestamp >= ago(24h)
),
all_events as (
 find event logs
 | filter timestamp >= ago(24h)
)
find error_events
| select {
  date_trunc('hour', timestamp) as hour,
  count() as error_count
 }
| group_by date_trunc('hour', timestamp)
| order_by hour desc
```
```
-- Good: aliased source makes join references unambiguous
find entity "pipeline:pipeline_execution" p
| join entity artifact a on p.artifact_id = a.id
| select { p.pipeline_id, a.tag, p.status }
```
```
-- More efficient: filter before aggregation
find event "ccm:unified_table"
| filter startTime >= ago(30d)
| select { region, sum(cost) }
| group_by region

-- Less efficient: filter after aggregation
find event "ccm:unified_table"
| select { region, sum(cost) }
| group_by region
| filter sum(cost) > 1000
```
```
with recent_failures as (
 find entity "pipeline:pipeline_execution"
 | filter is_failed = true
 | filter start_time >= ago(7d)
),
failure_summary as (
 find recent_failures
 | select { pipeline_id, count() as count }
 | group_by pipeline_id
)
find failure_summary
| order_by count desc
| limit 10
```
```
-- Correct
find event "ccm:unified_table"
| select { region, cloudProvider, sum(cost) as total }
| group_by region, cloudProvider

-- Incorrect: cloudProvider missing from group_by
find event "ccm:unified_table"
| select { region, cloudProvider, sum(cost) as total }
| group_by region
```
```
-- Unquoted (simple names only)
find event span

-- Quoted (required when name contains colons or spaces)
find entity "ccm:unified_table"
find entity "pipeline:pipeline_execution"
```
```
find entity "pipeline:pipeline_execution"
| filter start_time >= ago(7d)
| order_by start_time desc
| limit 500
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

HQL is a domain-specific query language for querying heterogeneous data sources in the Harness Data Platform. It provides a unified interface for querying events, entities, metrics, and views across multiple database backends \(StarRocks, AlloyDB, BigQuery, PostgreSQL, MySQL\) with pipe-based operations and automatic SQL generation.