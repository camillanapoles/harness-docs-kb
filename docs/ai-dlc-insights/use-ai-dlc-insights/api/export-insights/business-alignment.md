---
title: "Replace BASE_URL with your Harness cluster URL <a href=\"#replace-baseurl-with-your-harness-cluster-url\" id=\"replace-baseurl-with-your-harness-cluster-url\"></a>"
path: /ai-dlc-insights/use-ai-dlc-insights/api/export-insights/business-alignment.md
depth: 4
in_degree: 4
out_degree: 2
images_b64: 0
---
# Replace BASE_URL with your Harness cluster URL <a href="#replace-baseurl-with-your-harness-cluster-url" id="replace-baseurl-with-your-harness-cluster-url"></a>
POST {BASE_URL}/v2/insights/ba/exports
```
```
{
"scope": {
"teamId": "1", // String identifier; use either teamId OR orgTreeName (not both)
"orgTreeName": "string",
"orgIdentifier": "string", // Required when using orgTreeName
"projectIdentifier": "string"
},
"dateRange": {
"start": "2026-01-01", // Required
"end": "2026-03-31" // Required
},
"metricGroups": ["CATEGORIZED", "UNCATEGORIZED"],
"options": {
"granularity": "MONTHLY" // Required
}
}
```
The following request fields are available:

Field

`scope.teamId`

Export data for a specific team.

`scope.orgTreeName`

Export data for an organization tree.

`dateRange.start`

Export start date \(`yyyy-MM-dd`\).

`dateRange.end`

Export end date \(`yyyy-MM-dd`\).

`metricGroups`

Optional filter for `CATEGORIZED` \(mapped to business investment categories\) or `UNCATEGORIZED` work \(not mapped to a business category\).

`options.granularity`

Reporting interval \(`WEEKLY`, `MONTHLY`, `QUARTERLY`\).

Poll the export until the status changes to `completed` or `no-data`.

The file name is `ba_{teamId}_{start}_{end}_{granularity}_{generatedAt}.csv.gz`. `{generatedAt}` is when the file was generated: `20260924_133332` means 24 September 2026 at 13:33:32.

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

Dimension columns are `granularity`, `team`, `team_hierarchy`, `start_date`, and `end_date`. Each category adds six columns: `{category}_story_points_count`, `{category}_tickets_count`, `{category}_effort_days`, `{category}_story_points_percent`, `{category}_tickets_percent`, and `{category}_effort_percent`. The category prefix is the configured name, kept as-is, including spaces. `Uncategorized` is the uncategorized category name. A monthly `granularity` cell looks like `Jan 2026`. `KTLO` above is one account’s category name, not a fixed column list.

Downloads are gzip-compressed by default and export responses include team hierarchy information where applicable.

| [Previous Export Productivity Metrics](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/productivity.md) | [Next Export Issue Time-in-Status Data](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/time-in-status.md) |

Last updated 6 days ago

Was this helpful?
```bash
curl -X POST "${BASE_URL}/v2/insights/ba/exports?projectIdentifier=${PROJECT_ID}&orgIdentifier=${ORG_ID}" \

-H "Content-Type: application/json" \

-H "authorization: ApiKey <YOUR_SEI_API_KEY>" \

-d '{
"scope": {
"teamId": "1"
},
"dateRange": {
"start": "2026-08-24",
"end": "2026-09-20"
},
"options": {
"granularity": "weekly"
}
}'
```
```
{
"exportId": "exp_00001p9",
"status": "queued",
"createdAt": 1790256805207,
"message": "Export created successfully"
}
```
```html
# Replace BASE_URL with your Harness cluster URL <a href="#replace-baseurl-with-your-harness-cluster-url" id="replace-baseurl-with-your-harness-cluster-url"></a>
GET {BASE_URL}/v2/insights/ba/exports/{exportId}
```
```
{
"exportId": "exp_00001p9",
"status": "completed",
"createdAt": 1790256805207,
"completedAt": 1790256813073,
"download": {
"url": "/v2/insights/ba/exports/exp_00001p9/download",
"filename": "ba_1_2026-08-24_2026-09-20_weekly_20260924_133332.csv.gz",
"sizeBytes": 1202,
"contentType": "text/csv",
"compression": "gzip"
}
}
```
```html
# Replace BASE_URL with your Harness cluster URL <a href="#replace-baseurl-with-your-harness-cluster-url" id="replace-baseurl-with-your-harness-cluster-url"></a>
GET {BASE_URL}/v2/insights/ba/exports/{exportId}/download
```
```
granularity,team,team_hierarchy,start_date,end_date,KTLO_story_points_count,KTLO_tickets_count,KTLO_effort_days,KTLO_story_points_percent,KTLO_tickets_percent,KTLO_effort_percent
Jan 2026,Platform Team,Engineering/Platform,2026-01-01,2026-01-31,120,45,12.50,35.60,40.20,33.10
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Business Alignment Export API exports Business Alignment \(BA\) metrics in CSV format for teams and organization trees.

Business Alignment exports help measure how engineering effort is distributed across categorized and uncategorized work, including investment areas such as KTLO, New Capability, Quality Improvements, and Security and Compliance.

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

Creates a new asynchronous Business Alignment export job.

```