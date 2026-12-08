---
title: "reports"
path: /release-orchestration/api-reference/reports.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Download ReportDirect link to heading(get-release-report-reportid-download)

get

Download the generated Excel report. The report must be in COMPLETED status. Returns the Excel file as a binary download.

Path parameters

reportId string Required

Query parameters

orgIdentifier string Optional

Organisation Identifier

projectIdentifier string Optional

Project Identifier

Header parameters

Harness-Account string Required

Account Identifier

Responses

200

Report file download \(Excel/XLSX\)

application/vnd.openxmlformats-officedocument.spreadsheetml.sheet

Response string · binary

400

Error Response body

application/json

403

404

get/release/report/\{reportId\}/download

```
GET /api/release/report/{reportId}/download HTTP/1.1
Harness-Account: text
Accept: */*
```
```
binary
```
### Get Report StatusDirect link to heading(get-release-report-reportid-status)

Get the status of a report generation job. Returns the current status, timestamps, and error information if the job failed.

Report status information

completedAt integer · int64 · nullable Optional

createdAt integer · int64 Optional

errorMessage string · nullable Optional

status string · enum Required Possible values:

totalReleases integer · nullable Optional

get/release/report/\{reportId\}/status

```
GET /api/release/report/{reportId}/status HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "completedAt": 1,
 "createdAt": 1,
 "errorMessage": "text",
 "reportId": "text",
 "status": "PENDING",
 "totalReleases": 1
}
```
### Generate Report for ReleaseDirect link to heading(post-release-releaseid-report-generate)

post

Generate an Excel report for a specific release within a time period. The report generation is asynchronous and returns a report job ID that can be used to track status and download the report.

releaseId string Required

Body

endTs integer · int64 Required

End timestamp in milliseconds \(Unix epoch\)

startTs integer · int64 Required

Start timestamp in milliseconds \(Unix epoch\)

Report generation job created successfully

post/release/\{releaseId\}/report/generate

```
POST /api/release/{releaseId}/report/generate HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 23

{
 "endTs": 1,
 "startTs": 1
}
```
```
{
 "reportId": "text",
 "status": "PENDING"
}
```
### Generate Report for Release GroupDirect link to heading(post-releasegroup-releasegroupid-report-generate)

Generate an Excel report for all releases in a release group within a time period. The report generation is asynchronous and returns a report job ID that can be used to track status and download the report.

releaseGroupId string Required

post/releaseGroup/\{releaseGroupId\}/report/generate

```
POST /api/releaseGroup/{releaseGroupId}/report/generate HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 23

### Generate Pending Actions ReportDirect link to heading(post-report-pending-actions-generate)

Generate an Excel report of the approvals and manual activity tasks pending in the given scope, as one workbook with an Approvals sheet and a Tasks sheet. Accepts the same filters as /approvals/pending and /tasks/pending \(every matching row is exported, up to a cap per sheet\). The report is built in the background; poll /release/report/\{reportId\}/status and download it from /release/report/\{reportId\}/download once COMPLETED.

myActions boolean Optional

When true, includes only approvals and tasks for activities triggered by the calling user. Equivalent to requestedBy=; mutually exclusive with requestedBy.

Default: `false`

pendingOnMe boolean Optional

When true, includes only approvals and tasks the calling user may act on.

requestedBy string Optional

When set, includes only approvals and tasks for activities triggered by this user identifier.

pendingOnUserId string Optional

When set, includes only approvals and tasks pending on this specific user identifier.

pendingOnOthers boolean Optional

When true, includes only approvals and tasks that are NOT pending on the specified user \(pendingOnUserId\) or, if pendingOnUserId is absent, NOT pending on the calling user.

post/report/pending-actions/generate

```
POST /api/report/pending-actions/generate HTTP/1.1
Harness-Account: text
Accept: */*
```
| [Previous Freeze](../../release-orchestration/api-reference/freeze.md) | [Next YAML Schema](../../release-orchestration/api-reference/yaml-schema.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.