---
title: "Replace BASE_URL with your Harness cluster URL <a href=\"#replace-baseurl-with-your-harness-cluster-url\" id=\"replace-baseurl-with-your-harness-cluster-url\"></a>"
path: /ai-dlc-insights/use-ai-dlc-insights/api/export-insights/efficiency.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
# Replace BASE_URL with your Harness cluster URL <a href="#replace-baseurl-with-your-harness-cluster-url" id="replace-baseurl-with-your-harness-cluster-url"></a>
POST {BASE_URL}/v2/insights/efficiency/exports
```
```
{
"scope": {
"teamId": "1", // String identifier; use either teamId OR orgTreeName (not both)
"orgTreeName": "string",
"orgIdentifier": "string", // Required when using orgTreeName
"projectIdentifier": "string",
"managerEmailId": "string" // Optional; scope export to a manager's teams
},
"dateRange": {
"start": "2026-01-01", // Required (yyyy-MM-dd)
"end": "2026-03-31" // Required (yyyy-MM-dd)
},
"metricGroups": ["lttc", "df", "mttr", "cfr", "summary"], // Use metricGroups OR metrics (mutually exclusive)
"metrics": ["LTTC", "DEPLOYMENT_FREQUENCY", "CFR"], // Alternative to metricGroups
"options": {
"granularity": "MONTHLY", // Required
"aggregation": "mean", // Optional; mean, median, p90, p95
"format": "csv", // Optional; csv
"workCategoryFilter": ["BUGS", "FEATURES"] // Optional; lttc only. Values: ["ALL"] (default, no split) | ["BUGS"] | ["FEATURES"] | ["BUGS","FEATURES"] (both)
}
}
```
The following request fields are available:

Field

`scope.teamId`

Export data for a specific team. Use either `teamId` or `orgTreeName`, not both.

`scope.orgTreeName`

Export data for an organization tree.

`scope.managerEmailId`

Optional. Scopes the export to a manager's teams.

`dateRange.start`

Export start date \(`yyyy-MM-dd`\).

`dateRange.end`

Export end date \(`yyyy-MM-dd`\).

`metricGroups`

Supported DORA metrics such as \(`lttc`\), \(`df`\), \(`mttr`\), \(`cfr`\), or aggregate DORA summary metrics \(`summary`\), and `work_items`. `df` is an alias for `deployment_frequency`, and `summary` is an alias for `rating`. Use `metricGroups` or `metrics`, not both.

`metrics`

Individual metric columns such as `LTTC`, `DEPLOYMENT_FREQUENCY`, or `CFR`. Use `metrics` or `metricGroups`, not both.

`options.granularity`

Reporting interval \(`WEEKLY`, `MONTHLY`, `QUARTERLY`\).

`options.aggregation`

Aggregation method \(`mean`, `median`, `p90`, `p95`\).

`options.format`

Export file format \(`csv`\).

`options.workCategoryFilter`

Optional. Applies only when `lttc` is included in `metricGroups`/`metrics`. Splits Lead Time for Changes by work item category. Values: `["ALL"]` \(default, no split\), `["BUGS"]`, `["FEATURES"]`, or `["BUGS","FEATURES"]` \(both\).

#### Available metric groupsDirect link to heading(available-metric-groups)

The following Efficiency metric groups are available:

Metric Group

Included Metrics

`lttc`

`PLANNING`, `CODING`, `REVIEW`, `BUILD`, `DEPLOY`, `LTTC`

`work_items`

`TOTAL_WORK_ITEMS`, `PR_ASSOCIATIONS`, `PERCENTAGE_PR_ASSOCIATED`

`deployment_frequency`

`cfr`

`TOTAL_SUCCESS`, `TOTAL_FAILURES`, `CFR`

`mttr`

`rating`

`OVERALL_RATING`

Poll the export until the status changes to `completed` or `no-data`.

The file name is `efficiency_{teamId}_{start}_{end}_{granularity}_{generatedAt}.csv.gz`. `{generatedAt}` is when the file was generated: `20260924_133110` means 24 September 2026 at 13:31:10.

The following export statuses are available:

Status

`queued`

Export queued.

`processing`

Export in progress.

`completed`

Export ready.

`no-data`

Export completed successfully, but no rows matched the request.

`failed`

Export failed.

`cancelled`

Export was cancelled.

Downloads the generated CSV export file.

Downloads are gzip-compressed by default and export responses include team hierarchy information where applicable.

**Example 2: Export Team Efficiency Report \(DORA Metrics\)**
- **Default Calculation Type:** If `calculationType` is not specified for Efficiency metrics, it defaults to `MEAN`.

To configure Efficiency metrics with `EfficiencyRequestDto`:
- `metrics` \(required\): List of efficiency metric names to include in the export.
- `calculationType` \(optional\): Aggregation method \(defaults to `MEAN`\).

The following Efficiency \(DORA\) metrics are available:

Metric Name

Context

Unit

`LEAD_TIME_FOR_CHANGES`

Days \(CSV contains numeric values without unit labels\)

Measures the time from code commit to production deployment.

Key indicator of delivery speed and process efficiency.

Lower lead times indicate faster feature delivery and more agile development.

Industry benchmark: Elite performers achieve lead times under 1 day.

Deployments per time period \(affected by `granularity`\)

Tracks how often code is deployed to production.

Indicates team's ability to deliver value continuously.

Higher frequency suggests better automation and CI/CD maturity.

Example: 20 means 20 deployments per week \(if granularity is weekly\).

Industry benchmark: Elite performers deploy multiple times per day.

`CHANGE_FAILURE_RATE`

Percentage \(0–100, CSV contains numeric values without unit labels\)

Percentage of deployments that cause failures in production.

Measures quality and stability of releases.

Lower rates indicate better testing, quality assurance, and deployment practices.

Industry benchmark: Elite performers maintain CFR below 15%.

`MEAN_TIME_TO_RESTORE`

Mean Time to Restore \(MTTR\)

Time to recover from a production failure or incident \(aggregated using `calculationType`\).

Indicates team's incident response capability and system resilience.

Lower MTTR suggests effective monitoring, alerting, and rollback procedures.

Industry benchmark: Elite performers restore service in under 1 hour.

`OVERALL_DORA`

Overall DORA Score

Score/Rating \(implementation-specific\)

Composite metric combining all four DORA metrics.

Provides holistic view of team's DevOps performance.

Used to classify teams as Elite, High, Medium, or Low performers.

Based on Google's DORA State of DevOps research.

| [Previous Export Insights](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights.md) | [Next Export Sprint Metrics](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/sprint.md) |

Last updated 6 days ago

Was this helpful?

```bash
curl -X POST "${BASE_URL}/v2/insights/efficiency/exports?projectIdentifier=${PROJECT_ID}&orgIdentifier=${ORG_ID}" \

-H "Content-Type: application/json" \

-H "authorization: ApiKey <YOUR_SEI_API_KEY>" \

-d '{
"scope": {
"teamId": "1"
},
"dateRange": {
"start": "2026-01-01",
"end": "2026-03-31"
},
"metricGroups": ["lttc", "df", "mttr", "cfr", "summary"], // Use metricGroups OR metrics
"options": {
"granularity": "MONTHLY",
"aggregation": "mean",
"format": "csv",
"workCategoryFilter": ["BUGS", "FEATURES"] // ALL | BUGS | FEATURES | ["BUGS","FEATURES"]
}
}'
```
```
{
"exportId": "exp_2B3C4D5E",
"createdAt": 1790256442830,
"message": "Export created successfully"
}
```
```
{
"exportId": "exp_2B3C4D5E",
"createdAt": 1790256442830,
"message": "Using existing export with identical parameters"
}
```
```html
# Replace BASE_URL with your Harness cluster URL <a href="#replace-baseurl-with-your-harness-cluster-url" id="replace-baseurl-with-your-harness-cluster-url"></a>
GET {BASE_URL}/v2/insights/efficiency/exports/{exportId}
```
```
{
"exportId": "exp_00001p6",
"status": "completed",
"download": {
"url": "/v2/insights/efficiency/exports/exp_00001p6/download",
"filename": "efficiency_1_2026-08-24_2026-09-20_weekly_20260924_133110.csv.gz",
"sizeBytes": 564,
"contentType": "text/csv",
"compression": "gzip"
}
}
```
```html
# Replace BASE_URL with your Harness cluster URL <a href="#replace-baseurl-with-your-harness-cluster-url" id="replace-baseurl-with-your-harness-cluster-url"></a>
GET {BASE_URL}/v2/insights/efficiency/exports/{exportId}/download
```
```bash
# Replace BASE_URL with your Harness cluster URL (e.g. https://app.harness.io) <a href="#replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio" id="replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio"></a>
curl -X POST "${BASE_URL}/v2/insights/teams/reports?format=csv&projectIdentifier=myproject" \

-H "authorization: ApiKey <YOUR_API_KEY>" \

-d '{
"dateStart": "2024-01-01",
"dateEnd": "2024-12-31",
"teamRefId": 123,
"efficiency": {
"metrics": ["LEAD_TIME_FOR_CHANGES", "DEPLOYMENT_FREQUENCY", "MEAN_TIME_TO_RESTORE"]
}
}' \

--output efficiency_report.csv
```
```
{
"metrics": ["LEAD_TIME_FOR_CHANGES", "DEPLOYMENT_FREQUENCY"],
"calculationType": "MEAN"
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness AIDI provides APIs to export in CSV format for teams and organization trees. There are two available APIs:
- **V2 Efficiency Export API \(recommended\)**: Asynchronous export API for scalable DORA metric exports.
- **Legacy Reports API**: Synchronous CSV export API maintained for backward compatibility.

The V2 Efficiency Export API provides asynchronous exports for DORA metrics including Lead Time for Changes \(LTTC\), Deployment Frequency \(DF\), Mean Time to Restore \(MTTR\), and Change Failure Rate \(CFR\).

#### AuthenticationDirect link to heading(authentication)

All requests require the following headers:

Header

Value

`authorization`

`ApiKey <YOUR_SEI_API_KEY>`

`Content-Type`

`application/json`

You must also include the following query parameters on all requests:

Parameter

Description

`projectIdentifier`

Harness project identifier

`orgIdentifier`

Harness organization identifier

### Export workflowDirect link to heading(export-workflow)

Creates a new asynchronous Efficiency export job.

```