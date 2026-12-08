---
title: "Replace BASE_URL with your Harness cluster URL <a href=\"#replace-baseurl-with-your-harness-cluster-url\" id=\"replace-baseurl-with-your-harness-cluster-url\"></a>"
path: /ai-dlc-insights/use-ai-dlc-insights/api/export-insights/index.md
depth: 4
in_degree: 2
out_degree: 6
images_b64: 0
---
# Replace BASE_URL with your Harness cluster URL <a href="#replace-baseurl-with-your-harness-cluster-url" id="replace-baseurl-with-your-harness-cluster-url"></a>
POST {BASE_URL}/v2/insights/{EXPORT_TYPE}/exports
```
```html
# Replace BASE_URL with your Harness cluster URL <a href="#replace-baseurl-with-your-harness-cluster-url" id="replace-baseurl-with-your-harness-cluster-url"></a>
GET {BASE_URL}/v2/insights/{EXPORT_TYPE}/exports/{exportId}
```
```html
# Replace BASE_URL with your Harness cluster URL <a href="#replace-baseurl-with-your-harness-cluster-url" id="replace-baseurl-with-your-harness-cluster-url"></a>
GET {BASE_URL}/v2/insights/{EXPORT_TYPE}/exports/{exportId}/download
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness AIDI provides asynchronous CSV export APIs for exporting data from the out-of-the-box dashboards on the **Insights** page. Downloads are gzip-compressed by default for large exports. All exports are scoped to the authenticated account, and export responses include team hierarchy fields where applicable.

### Export APIsDirect link to heading(export-apis)

Export Type

Description

[Efficiency \(DORA\)](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/efficiency.md)

Export DORA metrics including Lead Time to Change \(LTTC\), Deployment Frequency \(DF\), Mean Time to Restore \(MTTR\), and Change Failure Rate \(CFR\) metrics.

[Sprint](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/sprint.md)

Export sprint analytics and sprint metrics.

[Productivity](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/productivity.md)

Export Productivity metrics for developers, teams, and orgs.

[Business Alignment](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/business-alignment.md)

Export categorized and uncategorized engineering effort metrics.

[Issue Time-in-Status](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/time-in-status.md)

Export issue lifecycle duration and status transition data.

#### Harness base URLsDirect link to heading(harness-base-urls)

All AIDI export APIs are scoped to a region-specific service endpoint. Every API path is a relative URI and must be prefixed with the appropriate AIDI base URL for your Harness environment.

Environment

Base URL

Prod 1

https://app.harness.io/prod1/sei/api/

Prod 2

https://app.harness.io/gratis/sei/api/

EU

https://accounts.eu.harness.io/sei/api/

### Export workflowDirect link to heading(export-workflow)

Productivity, Efficiency, Sprint, and Business Alignment exports follow this asynchronous workflow:
1. Create an export job
2. Poll export status
3. Download the generated CSV file

Creates a new asynchronous export job.

`EXPORT_TYPE` is `productivity`, `efficiency`, `sprints`, or `ba`.

If an identical export request is submitted within 30 minutes of a previous request, the API returns the existing export instead of creating a new export job.

Poll the export until the status changes to `completed` or `no-data`. Only `completed` has a file to download.

The following export statuses are available:

Status

`queued`

Export queued.

`processing`

Export in progress.

`completed`

Export ready to download.

`no-data`

Export completed successfully, but no rows matched the request.

`failed`

Export failed.

`cancelled`

Export was cancelled.

Downloads the generated CSV export file.

Harness recommends using team-scoped exports instead of full organization exports whenever possible, especially for large datasets. For large or scheduled exports, run jobs during off-peak hours to reduce the likelihood of delays or timeouts.

After creating an export job, poll the export status endpoint instead of repeatedly creating new export requests. When supported, you can use `metricGroups` instead of long lists of individual metrics to simplify request payloads and improve maintainability.

| [Previous Export Issue Time-in-Status Data](../../../../ai-dlc-insights/use-ai-dlc-insights/api/export-insights/time-in-status.md) | [Next Activity Logs](../../../../ai-dlc-insights/management-and-administration/activity-logs.md) |

Last updated 6 days ago

Was this helpful?
```