---
title: "tasks"
path: /release-orchestration/api-reference/tasks.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### List pending manual activity tasks in a scopeDirect link to heading(get-tasks-pending)

get

Returns manual activity tasks that are in a pending state \(activity status RUNNING, ON\_HOLD, or OUTPUT\_WAITING\) within the given scope. When myTasks is true, only tasks assigned to the calling user \(via user\_reference\_id or user\_groups membership\) are returned.

Query parameters

orgIdentifier string Optional

Organisation Identifier

projectIdentifier string Optional

Project Identifier

myTasks boolean Optional

When true, returns only tasks for activities triggered by the calling user. Equivalent to requestedBy=.

Default: `false`

pendingOnMe boolean Optional

When true, returns only tasks assigned to the calling user \(by user\_reference\_id or user\_groups\).

requestedBy string Optional

When set, returns only tasks for activities triggered by this user identifier.

pendingOnUserId string Optional

When set, returns only tasks assigned to this specific user identifier \(by user\_reference\_id or user\_groups membership\). Distinct from pendingOnMe, which resolves to the calling user. When absent, all tasks are returned regardless of assignee.

pendingOnOthers boolean Optional

When true, returns only tasks that are NOT pending on the specified user \(pendingOnUserId\) or, if pendingOnUserId is absent, NOT pending on the calling user.

nextCursor string Optional

Opaque forward cursor returned by the previous page's nextCursor field. Omit for the first page.

previousCursor string Optional

Opaque backward cursor returned by the previous page's prevCursor field. Pass to navigate backward.

sort string Optional

Sort criteria: FIELD,DIRECTION — e.g. CREATED\_AT,ASC or CREATED\_AT,DESC. Valid fields: CREATED\_AT. Valid directions: ASC, DESC. Defaults to CREATED\_AT,ASC when absent.

size integer Optional

Maximum number of tasks to return per page

Default: `20`

Header parameters

Harness-Account string Required

Account Identifier

Responses

200

Pending manual activity tasks in the given scope

application/json

Cursor-paginated list of pending manual activity tasks

currentSize integer Optional

Number of items in this page

hasMore boolean Optional

Whether additional pages are available

Opaque forward cursor. Pass as nextCursor on the next request. Absent when hasMore is false.

prevCursor string Optional

Opaque backward cursor. Pass as previousCursor on the next request to navigate backward. Absent when this is the first page.

400

Error Response body

403

500

get/tasks/pending

```
GET /api/tasks/pending HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "actualDuration": "text",
   "createdAt": 1,
   "description": "text",
   "executionContext": {
    "activityExecutionId": "text",
    "activityId": "text",
    "activityName": "text",
    "orgId": "text",
    "phaseExecutionId": "text",
    "phaseId": "text",
    "phaseName": "text",
    "processExecutionId": "text",
    "processId": "text",
    "processName": "text",
    "projectId": "text",
    "releaseId": "text",
    "releaseName": "text",
    "releaseVersion": "text"
   },
   "expectedDuration": "text",
   "failureInfo": {
    "code": "text",
    "msg": "text"
   },
   "identifier": "text",
   "lastUpdatedAt": 1,
   "name": "text",
   "required": true,
   "status": "TODO",
   "taskExecutionId": "text",
   "triggeredBy": {
    "avatar": "text",
    "email": "text",
    "id": "text",
    "name": "text",
    "triggerType": "MANUAL"
   },
   "userGroups": "text",
   "userReferenceId": "text"
  }
 ],
 "currentSize": 1,
 "hasMore": true,
 "nextCursor": "text",
 "prevCursor": "text"
}
```
| [Previous Approvals](../../release-orchestration/api-reference/approvals.md) | [Next Artifact Tracker](../../release-orchestration/api-reference/artifact-tracker.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.