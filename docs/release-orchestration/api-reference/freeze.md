---
title: "freeze"
path: /release-orchestration/api-reference/freeze.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Get Freeze Details by IdentifiersDirect link to heading(get-freeze-details-freezeidentifier)

get

Retrieve detailed freeze information including entity extraction for a specific freeze.

Path parameters

freeze\_identifier string Required

The freeze identifier to get details for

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

Detailed freeze information with entity extraction

application/json

description string Optional

Freeze description

expectedEndTs integer · int64 Required

Expected end timestamp

expectedStartTs integer · int64 Required

Expected start timestamp

Freeze identifier

name string Required

Freeze name

orgIdentifier string Required

Organization identifier

projectIdentifier string Required

status string · enum Optional

Freeze status

Possible values:

400

Error Response body

403

404

500

get/freeze/details/\{freeze\_identifier\}

```
GET /api/freeze/details/{freeze_identifier} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "description": "text",
 "entities": {
  "environmentTypes": [
   "text"
  ],
  "environments": [
   "text"
  ],
  "organizations": [
   "text"
  ],
  "pipelines": [
   "text"
  ],
  "projects": [
   "text"
  ],
  "services": [
   "text"
  ]
 },
 "expectedEndTs": 1,
 "expectedStartTs": 1,
 "freeze_identifier": "text",
 "name": "text",
 "orgIdentifier": "text",
 "projectIdentifier": "text",
 "status": "Enabled"
}
```
### Get Freeze List by TimestampDirect link to heading(get-freeze-list)

Retrieve a paginated list of freeze information for all active freezes that overlap with the specified time range \(startTime to endTime\).

startTime integer · int64 Required

Start timestamp for filtering freeze recurrences \(in milliseconds\)

endTime integer · int64 Required

End timestamp for filtering freeze recurrences \(in milliseconds\)

cursor string Optional

Cursor for pagination

limit integer · max: 500 Optional

Maximum number of items to return

Default: `50`

Paginated list of freeze information

Paginated response containing freeze list items

last boolean Required

Whether this is the last page of results

get/freeze/list

```
GET /api/freeze/list?startTime=1&endTime=1 HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "freezes": [
  {
   "expectedEndTs": 1,
   "expectedStartTs": 1,
   "identifier": "text",
   "name": "text",
   "orgIdentifier": "text",
   "projectIdentifier": "text"
  }
 ],
 "last": true,
 "nextRequest": {
  "cursor": "text",
  "limit": 1
 }
}
```
| [Previous Conflicts](../../release-orchestration/api-reference/conflicts.md) | [Next Reports](../../release-orchestration/api-reference/reports.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.