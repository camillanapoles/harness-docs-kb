---
title: "Replace BASE_URL with your Harness cluster URL <a href=\"#replace-baseurl-with-your-harness-cluster-url\" id=\"replace-baseurl-with-your-harness-cluster-url\"></a>"
path: /ai-dlc-insights/use-ai-dlc-insights/api/export-insights/sprint.md
depth: 4
in_degree: 4
out_degree: 2
images_b64: 0
---
# Replace BASE_URL with your Harness cluster URL <a href="#replace-baseurl-with-your-harness-cluster-url" id="replace-baseurl-with-your-harness-cluster-url"></a>
POST {BASE_URL}/v2/insights/sprints/exports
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
"options": {
"granularity": "MONTHLY" // Optional; defaults to sprint. A sprint-level request is stored as sprint.
},
"metricGroups": ["work", "delivery", "analysis"], // Use metricGroups OR metrics (mutually exclusive)
"metrics": ["Sprint_Commit", "Total_Work_Delivered", "Churn_Rate"] // Alternative to metricGroups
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

`options.granularity`

Reporting interval \(`SPRINT`, `WEEKLY`, `MONTHLY`, `QUARTERLY`\). Optional. Defaults to `sprint`.

`metricGroups`

High-level business groups, i.e. `work`, `delivery`, `deliveryAnalysis`, or `analysis`.

`metrics`

 such as `Sprint_Commit`, `Total_Work_Delivered`, or `Churn_Rate`.

#### Available metric groupsDirect link to heading(available-metric-groups)

The following Sprint metric groups are available:

Metric Group

Sprint-level Metrics

Team-level Metrics

`work`

`SPRINT_COMMIT`, `SPRINT_CREEP`, `SPRINT_SIZE`, `SCOPE_CREEP_PERCENT`

`delivery`

`TOTAL_WORK_DELIVERED`, `DELIVERED_COMMIT`, `MISSED_COMMIT`, `DELIVERED_CREEP`, `MISSED_CREEP`, `TOTAL_DELIVERED_WORK_VS_COMMITTED_WORK`

`TOTAL_WORK_DELIVERED`, `SPRINT_VELOCITY`, `DELIVERED_COMMIT`, `MISSED_COMMIT`, `DELIVERED_CREEP`, `MISSED_CREEP`, `TOTAL_DELIVERED_WORK_VS_COMMITTED_WORK`

`deliveryAnalysis`

`COMMITTED_WORK_DELIVERED_PERCENT`, `CREEP_WORK_DELIVERED_PERCENT`, `TOTAL_WORK_DELIVERED_PERCENT`

`analysis`

`TICKETS_REMOVED_MID_SPRINT`, `WORK_REMOVAL_RATE`, `CHURN_RATE`

`TICKETS_REMOVED_MID_SPRINT`, `WORK_REMOVAL_RATE`, `CHURN_RATE`, `PREDICTABILITY_DELIVERY_CONSISTENCY`, `PREDICTABILITY_RELIABILITY_OF_COMMITMENT`

The following options are available:

Option

`computationMode`

Export sprint metrics using `STORY_POINTS` or `TICKETS`. This matches the Sprint UI reporting mode.

`metricLevel`

Export metrics grouped by `team` or `sprint`.

`granularity`

Reporting interval such as `SPRINT` or `MONTHLY`.

Poll the export until the status changes to `completed` or `no-data`.

The file name is `sprint_{story_points|work_items}_{teamId}_{start}_{end}_{metricLevel}_{generatedAt}.csv.gz`. `{generatedAt}` is when the file was generated: `20260924_132842` means 24 September 2026 at 13:28:42.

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

| [Previous Export Efficiency Metrics](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/efficiency.md) | [Next Export Productivity Metrics](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/productivity.md) |

Last updated 6 days ago

Was this helpful?
```bash
curl -X POST "${BASE_URL}/v2/insights/sprints/exports?projectIdentifier=${PROJECT_ID}&orgIdentifier=${ORG_ID}" \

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
"metricGroups": ["work", "delivery", "deliveryAnalysis", "analysis"],
"options": {
"metricLevel": "team",
"granularity": "weekly",
"format": "csv",
"computationMode": "STORY_POINTS"
}
}'
```
```perl
{
"exportId": "exp_7a8b9c0d",
"createdAt": 1790256519627,
"createdBy": {
"userId": "user_123",
"name": "John Doe",
"email": "john.doe@company.com"
},
"metadata": {
"scope": {
"teamId": "1"
},
"dateRange": {
"start": "2026-08-24",
"end": "2026-09-20"
},
"metricGroups": [
"work",
"delivery",
"deliveryAnalysis",
"analysis"
],
"options": {
"metricLevel": "TEAM",
"granularity": "weekly",
"aggregation": "mean",
"format": "csv",
"compression": "gzip"
}
},
"message": "Export created successfully"
}
```
```html
# Replace BASE_URL with your Harness cluster URL <a href="#replace-baseurl-with-your-harness-cluster-url" id="replace-baseurl-with-your-harness-cluster-url"></a>
GET {BASE_URL}/v2/insights/sprints/exports/{exportId}
```
```perl
{
"exportId": "exp_7a8b9c0d",
"status": "completed",
"createdAt": 1790256519627,
"completedAt": 1790256522816,
"createdBy": {
"userId": "user_123",
"name": "John Doe",
"email": "john.doe@company.com"
},
"scope": {
"teamId": "1"
},
"download": {
"url": "/v2/insights/sprints/exports/exp_7a8b9c0d/download",
"filename": "sprint_story_points_1_2026-08-24_2026-09-20_TEAM_20260924_132842.csv.gz",
"sizeBytes": 1629,
"contentType": "text/csv",
"compression": "gzip"
},
"metadata": {
"dateRange": {
"start": "2026-08-24",
"end": "2026-09-20"
},
"options": {
"metricLevel": "TEAM",
"granularity": "weekly",
"format": "csv",
"compression": "gzip"
}
}
}
```
```html
# Replace BASE_URL with your Harness cluster URL <a href="#replace-baseurl-with-your-harness-cluster-url" id="replace-baseurl-with-your-harness-cluster-url"></a>
GET {BASE_URL}/v2/insights/sprints/exports/{exportId}/download
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Sprint Export API exports analytics and sprint-level reporting data in CSV format.

Use sprint exports to analyze sprint completion trends, work distribution, throughput, and sprint health metrics across teams and organization trees.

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

Creates a new asynchronous sprint export job.

```