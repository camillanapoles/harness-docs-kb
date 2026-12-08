---
title: "Replace BASE_URL with your Harness cluster URL (e.g. https://app.harness.io) <a href=\"#replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio\" id=\"replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio\"></a>"
path: /ai-dlc-insights/use-ai-dlc-insights/api/export-insights/productivity.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
# Replace BASE_URL with your Harness cluster URL (e.g. https://app.harness.io) <a href="#replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio" id="replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio"></a>
POST {BASE_URL}/v2/insights/productivity/exports
```
**Request Body**

Provide exactly one of `metricGroups` or `metrics`, and exactly one of `scope.teamId` or `scope.orgTreeName`.

**Configuration**

Field

`scope`

Defines the export scope \(organization tree or specific team\).

`dateRange`

Start and end dates for the export period.

`metricGroups`

Groups of Productivity metrics to export.

`metrics`

Individual metrics to export.

`options.metricLevel`

Export level: `developer` or `team`.

`options.aggregation`

Aggregation method \(`mean`\).

`options.granularity`

Reporting interval \(`weekly`, `monthly`, or `quarterly`\).

`options.format`

Export format \(`csv`\).

#### Available metric groupsDirect link to heading(available-metric-groups)

The following Productivity metric groups are available:

Metric Group

Developer-level Metrics

Team-level Metrics

`activity`

`CODING_DAYS`

`velocity`

`PR_CYCLE_TIME_DAYS_AVG`, `AVG_TIME_TO_COMPLETE`

`PR_CYCLE_TIME_DAYS_AVG`, `PR_VELOCITY`, `AVG_TIME_TO_COMPLETE`

`volume`

`PR_MERGED`, `PR_MERGED_SMALL`, `PR_MERGED_MEDIUM`, `PR_MERGED_LARGE`, `LOC_ADDED`, `LOC_REMOVED`, `WORK_COMPLETED`, `WORK_FEATURES_COMPLETED`, `WORK_BUGS_COMPLETED`, `WORK_OTHER_COMPLETED`

`PR_MERGED`, `PR_MERGED_SMALL`, `PR_MERGED_MEDIUM`, `PR_MERGED_LARGE`, `WORK_COMPLETED`, `WORK_FEATURES_COMPLETED`, `WORK_BUGS_COMPLETED`, `WORK_OTHER_COMPLETED`, `WORK_COMPLETED_PER_DEVELOPER_AVG`

`quality`

`REWORK_PERCENT`, `REWORK_PERCENT_RECENT`, `REWORK_PERCENT_LEGACY`, `LOC_REFACTORED`, `LOC_REFACTORED_RECENT`, `LOC_REFACTORED_LEGACY`, `PR_MISSING_TICKETS`

`REWORK_PERCENT`, `REWORK_PERCENT_RECENT`, `REWORK_PERCENT_LEGACY`, `LOC_REFACTORED`, `LOC_REFACTORED_RECENT`, `LOC_REFACTORED_LEGACY`, `LOC_TOTAL`

`collaboration`

`REVIEW_COMMENTS_PER_PR_AVG`, `REVIEW_TIME_TO_FIRST_COMMENT_HRS_AVG`

To export an entire organization tree:

To export a specific team:

**Example Request**

**Responses**

202 Accepted

Returned when a new export job is successfully created.

200 OK \(Existing Export Reused\)

Returned when an identical export already exists.

#### Check Export StatusDirect link to heading(check-export-status)

Poll the export status endpoint until the export reaches `completed` or `no-data`. Only `completed` has a file to download.

**Example Response**

The file name is `productivity_{teamId}_{start}_{end}_{metricLevel}_{generatedAt}.csv.gz`. `metricLevel` is `DEVELOPER` or `TEAM`. `{generatedAt}` is when the file was generated: `20260924_133211` means 24 September 2026 at 13:32:11. This sample is a team-level export for team `1`.

The following export statuses are available:

Status

`queued`

Export is waiting to be processed

`processing`

Export is currently being generated

`completed`

Export is ready for download

`no-data`

Export completed successfully, but no rows matched the request.

`failed`

Export failed due to an error

`cancelled`

Export was cancelled.

#### Download ExportDirect link to heading(download-export)

Downloads the generated CSV file.

V2 async Productivity exports are gzip-compressed \(`.csv.gz`\).

#### List ExportsDirect link to heading(list-exports)

Retrieve historical export jobs.

The Legacy Reports API provides synchronous exports for team and contributor-level Productivity metrics.

This API is maintained for backward compatibility. Use the V2 Export API for new integrations.

Both team-level and individual-level exports use the same endpoint. The behavior depends on the parameters you include in the request body.

**Endpoint**: `POST /v2/insights/teams/reports`

**Authentication**: Requires an `x-api-key` header with an API key generated from your Harness account. Go to [Manage API keys](../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to generate an API key.

Exports aggregate Productivity metrics per team.

**Request Body:** `ExportRequestDTO` \(go to for the fields\)

**Response:** A CSV file containing one row per team and one column per metric.

**Request body structure**

For `ExportRequestDTO`:

**Field descriptions**

Type

Required

`collectionId`

`String`

Yes

Identifier for the team of developers. If your in-app URL contains `?insightType=productivity&collectionId=6036`, then the `collectionId` is `6036`.

`dateStart`

`Date (yyyy-MM-dd)`

Start date for the report period.

`dateEnd`

End date for the report period.

Time unit for rate-based metrics \(daily, weekly, monthly\).

`teamRefId`

`Number`

No

Team identifier. CSV will include this team and all child teams under it.

`productivity`

`ProductivityRequestDto`

Productivity metrics configuration.

`teamRefId` and `collectionId` refer to the same underlying team/collection identifier. Use the same value for both fields when exporting by team.

To find your collection ID in Harness AIDI, navigate to any team in the Org Tree on the **Insights** page, look at the page URL, and copy the value after `collectionId=`.

**Granularity**

The `granularity` field specifies the time unit for rate-based metrics, which measure counts over time. It affects how certain metrics are calculated and reported.

Metrics affected by granularity include the following:
- `CODING_DAYS_PER_DEV`: For example, 3 coding days per week.
- `WORKTYPE_COMPLETED_PER_DEV`: For example, 1.22 work items completed per week.
- `DEPLOYMENT_FREQUENCY`: For example, 20 deployments per week.

Common granularity values include the following:
- `daily`: Metrics calculated per day.
- `weekly`: Metrics calculated per week.
- `monthly`: Metrics calculated per month.

**Nested objects**

To configure Productivity metrics with `ProductivityRequestDto`:
- `metrics` \(required\): List of productivity metric names to include in the export.

The following Productivity metrics are available:

Metric Name

Context

Unit

`TIME_TO_FIRST_COMMENT`

Days \(CSV contains numeric values without unit labels\)

Measures the average time taken for the first comment to be made on a pull request.

Helps track review responsiveness and team collaboration speed.

Lower values indicate faster initial engagement on PRs.

`PR_VELOCITY_PER_DEV`

PR Velocity per Developer

Lines of code per developer per time period \(affected by `granularity`\)

Measures the average PR size \(lines of code changed\) per developer.

Indicates developer productivity in terms of code contribution volume.

Helps identify development throughput patterns.

`WORKTYPE_COMPLETED_PER_DEV`

Work Completed per Developer

Work items per developer per time period \(affected by `granularity`\)

Tracks bugs resolved with priority per developer.

Measures developer contribution to bug resolution and issue completion.

Provides insights into issue resolution capacity.

Example: 1.22 means ~1.22 work items completed per week \(if granularity is weekly\).

`CODING_DAYS_PER_DEV`

Coding Days per Developer

Days per time period \(affected by `granularity`\)

Counts the number of days a developer actively contributed code.

Helps track developer engagement and activity levels.

Useful for understanding work patterns and availability.

Example: 3 means 3 coding days per week \(if granularity is weekly\).

`NUMBER_OF_COMMENTS_PER_PR`

Count \(dimensionless number\)

Average number of review comments per pull request.

Indicates code review thoroughness and collaboration intensity.

Higher values may suggest more complex changes or detailed review processes.

`AVG_TIME_TO_COMPLETE`

Average Time to Complete

Average time to complete a work item from start to finish.

Measures development cycle efficiency.

Helps identify bottlenecks in the development process.

**Response format**

**Success Response \(200 OK\)**
- **Content-Type:** `text/csv`
- **Content-Disposition:** `attachment; filename="<report_name>.csv"`
- **Body:** CSV file with report data.

The CSV file structure contains:
- One row per team \(including child teams\)
- One column per metric
- First row: Column headers with metric names
- Subsequent rows: Data rows with metric values for each team

Exports productivity metrics for individual developers within a team.

**Request Body:** `ContributorExportRequestDTO` \(go to for the fields\)

**Response:** A CSV file containing one row per developer and one column per metric.

For `ContributorExportRequestDTO`:

Time unit for rate-based metrics.

`includeRatings`

`Boolean`

Whether to include developer rating summaries.

`productivityContributors`

`ContributorMetricsConfig`

Metrics to include in the developer export.

The `granularity` field specifies the time unit used to normalize rate-based team metrics, which measure counts or activity over time. Granularity determines how these metrics are aggregated and represented in the CSV output.

Team-level metrics affected by granularity include the following:
- `CODING_DAYS`: For example, 3 coding days per week.
- `WORKTYPE_COMPLETED`: For example, 1.22 work items completed per week.
- `DEPLOYMENT_FREQUENCY`: For example, 20 deployments per week.

To configure Productivity metrics with `ContributorExportRequestDTO`:
- `metrics` \(required\): List of metric names to include in the export.

`PR_VELOCITY`

Measures average PR size \(lines of code changed\) per developer.

Indicates code contribution throughput over time.

Useful for understanding development volume across contributors.

`WORK_TYPE_COMPLETED`

Work Items Completed

Count per developer per time period \(affected by `granularity`\)

Number of prioritized work items completed by a contributor.

Helps assess individual delivery output.

Example: 2.1 means ~2.1 items/week if granularity is weekly.

Number of days the contributor actively wrote code.

Correlates with availability and engagement.

Days \(CSV contains numeric values without units\)

Time between PR creation and the first review comment.

Lower values reflect faster review responsiveness.

Review Intensity

Count

Average number of review comments per PR.

Indicates review depth or PR complexity.

Days

Time from work start to completion.

Higher values may indicate delays or larger tasks.

`NO_OF_PRS_WITH_MISSING_TICKETS`

PR Hygiene

Number of pull requests missing linked work items.

Useful for tracking process adherence and hygiene issues.

**Contributor ratings**

If you set `"includeRatings": true`, the CSV file includes rating columns for applicable metrics. Ratings appear only for metrics where performance tiers exist and reflect developer-specific data, not the team's aggregated value.

For example:

Collection Name

Lead Time for Changes \(mean\)

Lead Time for Changes Rating

Deployment Frequency

Deployment Frequency Rating

Mean Time to Restore \(mean\)

Mean Time to Restore Rating

Parent Team

15.53

Medium

0

—

45.97

Low
- **Content-Type:** `text/csv`
- **Content-Disposition:** `attachment; filename="<report_name>.csv"`
- **Body:** A CSV file with team-level report data.
- One row per collection, including: the org tree, each manager, the manager's direct reports, and individual contributors
- One column for the collection name
- One column per metric included in the export \(for example, `PR Velocity per Developer`\)

When the `metrics` array is empty, all available metrics for that category will be exported.

Harness recommends the following best practices when working with Productivity export APIs:
- Only CSV format is supported.
- All date fields must use the `yyyy-MM-dd` format.
- Export responses automatically include child teams beneath the specified team scope.
- Metric names are case-insensitive.
- If the `metrics` array is empty or omitted, all available metrics for that category are exported.
- Large exports may be automatically compressed as `.gz` files.
- For large organizations, prefer team-scoped exports over root org tree exports to reduce export size and avoid timeouts.

### TroubleshootingDirect link to heading(troubleshooting)

Why does exporting Productivity metrics for the entire org sometimes time out?

Exporting Productivity metrics for the entire org from the root node can time out due to the size of large org trees \(same limitation as the UI\).

To avoid timeouts when exporting, export at the team or group-level instead of requesting the entire org tree at once. Optionally, split large exports into multiple, smaller team-specific API calls.

| [Previous Export Sprint Metrics](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/sprint.md) | [Next Export Business Alignment Metrics](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/business-alignment.md) |

Last updated 6 days ago

Was this helpful?

```
{
"scope": {
"teamId": "456"
},
"dateRange": {
"start": "2026-08-24",
"end": "2026-09-20"
},
"metricGroups": [
"activity",
"velocity",
"volume",
"quality",
"collaboration"
],
"options": {
"metricLevel": "developer",
"aggregation": "mean",
"granularity": "monthly",
"format": "csv"
}
}
```
```
{
"scope": {
"orgTreeName": "Engineering" // This exports all teams and developers within the specified org tree.
}
}
```
```
{
"scope": {
"teamId": "456" // This exports metrics only for the specified team.
}
}
```
```bash
curl -X POST "${BASE_URL}/v2/insights/productivity/exports?projectIdentifier=${PROJECT_ID}&orgIdentifier=${ORG_ID}" \

-H "Content-Type: application/json" \

-H "authorization: ApiKey <YOUR_SEI_API_KEY>" \

-d '{
"scope": {
"teamId": "456"
},
"dateRange": {
"start": "2026-08-24",
"end": "2026-09-20"
},
"metricGroups": [
"activity",
"velocity"
],
"options": {
"metricLevel": "developer",
"aggregation": "mean",
"granularity": "monthly",
"format": "csv"
}
}'
```
```
{
"exportId": "exp_7a8b9c0d",
"createdAt": "2025-12-29T10:00:00Z",
"message": "Export created successfully"
}
```
```
{
"exportId": "exp_7a8b9c0d",
"createdAt": "2025-12-29T09:58:00Z",
"message": "Using existing export with identical parameters"
}
```
```html
# Replace BASE_URL with your Harness cluster URL (e.g. https://app.harness.io) <a href="#replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio" id="replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio"></a>
GET {BASE_URL}/v2/insights/productivity/exports/{exportId}
```
```
{
"exportId": "exp_7a8b9c0d",
"status": "completed",
"createdAt": "2025-12-29T10:00:00Z",
"completedAt": "2025-12-29T10:02:15Z",
"download": {
"url": "/v2/insights/productivity/exports/exp_7a8b9c0d/download",
"filename": "productivity_1_2026-08-24_2026-09-20_TEAM_20260924_133211.csv.gz",
"contentType": "text/csv"
}
}
```
```html
# Replace BASE_URL with your Harness cluster URL (e.g. https://app.harness.io) <a href="#replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio" id="replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio"></a>
GET {BASE_URL}/v2/insights/productivity/exports/{exportId}/download
```
```bash
curl -X GET "<BASE_URL>/v2/insights/productivity/exports/<EXPORT_ID>/download?projectIdentifier=<HARNESS_PROJECT_ID>&orgIdentifier=<HARNESS_ORG_ID>" \
--header 'authorization: Apikey <SEI_API_KEY>' > ~/<PATH>/<FILE_NAME>.csv.gz
```
```html
# Replace BASE_URL with your Harness cluster URL (e.g. https://app.harness.io) <a href="#replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio" id="replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio"></a>
GET {BASE_URL}/v2/insights/productivity/exports
```
```
{
"collectionId": "123",
"dateStart": "2024-01-01",
"dateEnd": "2024-12-31",
"teamRefId": 123,
"granularity": "weekly",
"productivity": {
"metrics": ["PR_VELOCITY_PER_DEV", "CODING_DAYS_PER_DEV"]
},
}
```
```
{
"metrics": ["PR_VELOCITY_PER_DEV", "CODING_DAYS_PER_DEV"]
}
```
```
{
"collectionId": "1",
"dateStart": "2025-11-03",
"dateEnd": "2025-11-30",
"granularity": "WEEKLY",
"includeRatings": true,
"productivityContributors": {
"metrics": [
"PR_VELOCITY",
"WORK_TYPE_COMPLETED",
"CODING_DAYS",
"TIME_TO_FIRST_COMMENT",
"NUMBER_OF_COMMENTS_PER_PR",
"AVG_TIME_TO_COMPLETE",
"NO_OF_PRS_WITH_MISSING_TICKETS"
]
}
}
```
```
{
"metrics": [
"PR_VELOCITY",
"WORK_TYPE_COMPLETED",
"CODING_DAYS",
"TIME_TO_FIRST_COMMENT",
"NUMBER_OF_COMMENTS_PER_PR",
"AVG_TIME_TO_COMPLETE",
"NO_OF_PRS_WITH_MISSING_TICKETS"
]
}
```
```bash
# Replace BASE_URL with your Harness cluster URL (e.g. https://app.harness.io) <a href="#replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio" id="replace-baseurl-with-your-harness-cluster-url-eg-httpsappharnessio"></a>
curl -X POST "${BASE_URL}/v2/insights/teams/reports?format=csv" \

-H "authorization: ApiKey <YOUR_API_KEY>" \

-d '{
"dateStart": "2024-01-01",
"dateEnd": "2024-03-31",
"teamRefId": 456,
"metricGroups": [
"activity",
"velocity",
"volume",
"quality",
"collaboration"
],
"options": {
"metricLevel": "developer",
"granularity": "weekly"
},
"productivity": {
"metrics": [
"PR_VELOCITY_PER_DEV",
"CODING_DAYS_PER_DEV",
"NUMBER_OF_COMMENTS_PER_PR"
]
}
}' \

--output team_productivity_report.csv
```
 -d '{
  "dateStart": "2024-01-01",
  "dateEnd": "2024-12-31",
  "teamRefId": 789,
  "productivity": {
   "metrics": []
  }
 }' \

 --output all_productivity_metrics.csv
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

AI DLC Insights provides APIs to export [Productivity](../../../../engineering-insights-classic/use-software-engineering-insights/analytics-and-reporting/productivity.md) metrics in CSV format for team, developer, and organization-level reporting. There are two available APIs:
- **V2 Export API \(recommended\)**: Asynchronous, scalable, and designed for large datasets and org-wide exports.
- **Legacy Reports API**: Synchronous export API for team and contributor reporting use cases.

Both APIs return CSV output but differ in execution model and request structure. The V2 Export API is recommended for new integrations and large-scale exports.

The V2 Export API provides asynchronous exports of Productivity metrics at the developer, team, or organization scope. The export workflow looks like:

This API is designed for large organization exports, automated reporting pipelines, scheduled data exports, historical analytics processing, and bulk developer or team reporting.

#### AuthenticationDirect link to heading(authentication)

All V2 export requests require authentication headers.

Header

Value

authorization

`ApiKey <YOUR_SEI_API_KEY>`

Content-Type

`application/json`

You must also include the following query parameters on all requests:

Parameter

Description

`projectIdentifier`

Harness project identifier

`orgIdentifier`

Harness organization identifier

#### Create Export JobDirect link to heading(create-export-job)

Create an asynchronous export job.

```