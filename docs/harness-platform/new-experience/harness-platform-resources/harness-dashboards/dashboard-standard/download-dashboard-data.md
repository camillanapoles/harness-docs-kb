---
title: "download-dashboard-data"
path: /harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/download-dashboard-data.md
depth: 5
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Download dashboard data as a CSV file from the Harness UI.
- Schedule recurring dashboard exports for email delivery.
- Use the `Data Export` API to export dashboards, widgets, or HQL query results and monitor export executions.

## Before you beginDirect link to heading(before-you-begin)

Before you begin, ensure you have the following:
- [Create a dashboard](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/create-dashboard.md): Create the dashboard that you want to export.
- [Manage API keys](../../../../../harness-platform/new-experience/harness-platform-resources/automation/api/add-and-manage-api-keys.md): Create a personal access token \(PAT\) to schedule a download from the UI. To use the API, you can use a PAT or service account token \(SAT\).

## Download a dashboardDirect link to heading(download-a-dashboard)

Download a dashboard as a CSV file when you need a one-time copy of its data.
1. Open the dashboard that you want to download.
2. Click the \(⋮\) icon in the dashboard header and select **Export data**.
3. In **Export dashboard data**, enter an **Export name** or keep the default name.
4. Under **Export type**, select **One-time**.
5. In **Format**, **CSV** is selected by default.
6. Click **Export now**.

## Schedule a downloadDirect link to heading(schedule-a-download)

Schedule a recurring export to deliver dashboard data by email at a specified frequency and time.
1. Open the dashboard that you want to schedule.
2. Click the \(⋮\) icon in the dashboard header and select **Export data**.
3. In **Export dashboard data**, edit the **Export name** if required.
4. Under **Export type**, select **Scheduled**.
5. Configure **Frequency**, **Day**, **Time**, and **Timezone**.
6. In **Format**, **CSV** is selected by default.
7. Enter a Harness **Personal Access Token \(PAT\)**. The scheduled export uses this token to run on your behalf.
8. In **Recipients**, select the user/s.
9. Click **Schedule export**.

## Download data using the APIDirect link to heading(download-data-using-the-api)

Use the following endpoints on your Harness host:

Method

Path

Purpose

`POST`

`/data-export/api/v1/exports`

Create a one-time export or a recurring scheduled export.

`GET`

`/data-export/api/v1/exports/{exportId}/status`

Get the current or most recent execution, including its download URL when available.

`/data-export/api/v1/exports/{exportId}/executions`

List the execution history for an export.

Include your account ID in the `accountIdentifier` query parameter and authenticate with `Authorization: Bearer $HARNESS_API_KEY`.

The following examples use these environment variables:

### Create a one-time exportDirect link to heading(create-a-one-time-export)

Omit `schedule` to create a one-time export. To export a dashboard, set `resource.type` to `dashboard` and provide the dashboard ID.

The response contains the export ID:

To export one widget instead of the entire dashboard, use the following resource object instead:

To export HQL query results, set `resource.type` to `hql` and provide a `queries` array. Each item requires a `name` and an `hql` query. Go to [Harness Query Language](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/harness-query-language.md) for query syntax.

You can also configure the following optional fields:

Field

Description

`filters`

Dashboard filter values to apply to the export.

`maxRows`

Maximum number of rows to include.

`timeRange.relative`

Relative time range using a positive integer and `m`, `h`, `d`, `w`, `M`, or `y`, such as `30d`.

`delivery`

Email delivery configuration. Recipients must use the same email domain as the user creating the export.

### Create a scheduled exportDirect link to heading(create-a-scheduled-export)

To create a recurring report, include a `schedule` object with a five-field UNIX cron expression and an IANA time zone.

This example runs every Monday at 08:00 in the specified time zone. The API reuses the PAT or SAT from the `Authorization` header for future executions. The token must remain valid for as long as the schedule runs. You can also provide a token in `schedule.patToken`.

### Check export status and download the dataDirect link to heading(check-export-status-and-download-the-data)

Set `EXPORT_ID` to the ID returned by the create request, and then configure the status endpoint:

Possible statuses are `queued`, `running`, `completed`, `completed_with_errors`, `failed`, `cancelled`, and `expired`. When the export completes, the response includes a time-limited `downloadUrl` with ZIP archive containing the CSV data. Download the archive before the URL expires. The response can also include progress, per-widget results, and error details.

### List execution historyDirect link to heading(list-execution-history)

Use the executions endpoint to review one-time exports or previous runs of a scheduled export:

Use `limit` and `offset` to filter the results. You can also filter by `startTime` and `endTime` using ISO 8601 timestamps. The response includes an `executions` field, the `total` number of matching executions, and `hasMore` to indicate if another page is available.

## Next stepsDirect link to heading(next-steps)
- Go to [Create widgets](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/create-widgets.md) to add or customize the visualizations in your dashboard.
- Go to [Harness Query Language](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/harness-query-language.md) to write queries for custom dashboard data exports.

| [Previous Create widgets](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/create-widgets.md) | [Next Harness Query Language \(HQL\)](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-standard/harness-query-language.md) |

Last updated 3 days ago

Was this helpful?
```
export HARNESS_HOST="https://YOUR_HARNESS_HOST"
export HARNESS_API_KEY="YOUR_PAT_OR_SAT"
export ACCOUNT_ID="YOUR_ACCOUNT_ID"
```
```bash
curl --request POST \

 "$HARNESS_HOST/data-export/api/v1/exports?accountIdentifier=$ACCOUNT_ID" \

 --header "Content-Type: application/json" \

 --data '{
  "name": "Monthly operations dashboard",
  "resource": {
   "type": "dashboard",
   "id": "DASHBOARD_ID"
  },
  "format": "csv",
  "maxRows": 1000,
  "timeRange": {
   "relative": "30d"
  }
 }'
```
```
{
 "exportId": "exp-123"
}
```
```
{
 "type": "widget",
 "dashboardId": "DASHBOARD_ID",
 "widgetId": "WIDGET_ID"
}
```
--data '{
"name": "Weekly operations dashboard",
"resource": {
"type": "dashboard",
"id": "DASHBOARD_ID"
},
"schedule": {
"cronExpression": "0 8 * * 1",
"timezone": "America/Los_Angeles"
},
"format": "csv",
"delivery": [
{
"type": "email",
"recipients": ["recipient@your-domain.com"]
}
]
}'
```
```php
curl --request GET \

"$HARNESS_HOST/data-export/api/v1/exports/$EXPORT_ID/status?accountIdentifier=$ACCOUNT_ID" \

--header "Authorization: Bearer $HARNESS_API_KEY"
```
 "$HARNESS_HOST/data-export/api/v1/exports/$EXPORT_ID/executions?accountIdentifier=$ACCOUNT_ID&limit=10&offset=0&status=completed,failed" \

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can download a dashboard from the Harness UI, or schedule recurring dashboard delivery by email. You can also use the `Data Export` API to create and monitor exports via API.

API exports are asynchronous and currently support CSV format. You can export a dashboard, a widget, or the results of one or more Harness Query Language \(HQL\) queries.