---
title: "approvals"
path: /release-orchestration/api-reference/approvals.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### List pending pipeline approvals for the activities in a scopeDirect link to heading(get-approvals-pending)

get

Collects the pipeline plan execution IDs of every pipeline activity in the given scope that is waiting for a user action, and returns the approval instances currently pending on them. Scope matching is exact: with no orgIdentifier/projectIdentifier only account-level activities are considered. Results are cursor-paginated; pass the lastSeenId and lastSeenCreatedAt from the previous response to fetch the next page.

Query parameters

orgIdentifier string Optional

Organisation Identifier

projectIdentifier string Optional

Project Identifier

myApprovals boolean Optional

When true, returns only approvals for activities triggered by the calling user. Equivalent to requestedBy=.

Default: `false`

pendingOnMe boolean Optional

When true, returns only approvals the calling user may act on \(pending on the caller\).

requestedBy string Optional

When set, returns only approvals for activities triggered by this user identifier.

pendingOnUserId string Optional

When set, the pipeline service is asked to return only approvals pending on this specific user identifier \(i.e. the user is in the approver list\). Distinct from pendingOnMe, which resolves to the calling user.

pendingOnOthers boolean Optional

When true, returns only approvals that are NOT pending on the specified user \(pendingOnUserId\) or, if pendingOnUserId is absent, NOT pending on the calling user.

nextCursor string Optional

Opaque forward cursor returned by the previous page's nextCursor field. Omit for the first page.

previousCursor string Optional

Opaque backward cursor returned by the previous page's prevCursor field. Pass to navigate backward.

sort string Optional

Sort criteria: FIELD,DIRECTION — e.g. DEADLINE,ASC or CREATED\_AT,DESC. Valid fields: DEADLINE, CREATED\_AT. Valid directions: ASC, DESC. Defaults to DEADLINE,ASC when absent.

size integer Optional

Maximum number of approvals to return per page

Default: `20`

Header parameters

Harness-Account string Required

Account Identifier

Responses

200

Pending approvals for the waiting pipeline activities in the given scope

application/json

Cursor-paginated list of pending approvals

currentSize integer Optional

Number of items in this page

hasMore boolean Optional

Whether additional pages are available

Opaque forward cursor. Pass as nextCursor on the next request to continue pagination. Absent when hasMore is false.

prevCursor string Optional

Opaque cursor for the previous backward page. Pass as previousCursor on the next request to navigate backward. Absent when this is the first page.

400

Error Response body

403

500

get/approvals/pending

```
GET /api/approvals/pending HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "accountIdentifier": "text",
   "approvalId": "text",
   "approvalMessage": "text",
   "createdAt": 1,
   "deadline": 1,
   "errorMessage": "text",
   "executionContext": {
    "activityExecutionId": "text",
    "activityId": "text",
    "activityName": "text",
    "orgId": "text",
    "parentActivityExecutionId": "text",
    "parentPhaseExecutionId": "text",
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
   "lastModifiedAt": 1,
   "nodeExecutionId": "text",
   "orgIdentifier": "text",
   "pipelineIdentifier": "text",
   "planExecutionId": "text",
   "projectIdentifier": "text",
   "runSequence": 1,
   "stageIdentifier": "text",
   "status": "text",
   "stepIdentifier": "text",
   "triggeredBy": {
    "avatar": "text",
    "email": "text",
    "id": "text",
    "name": "text",
    "triggerType": "MANUAL"
   },
   "type": "text",
   "userGroups": [
    "text"
   ]
  }
 ],
 "currentSize": 1,
 "hasMore": true,
 "nextCursor": "text",
 "prevCursor": "text"
}
```
| [Previous YAML Schema](../../release-orchestration/api-reference/yaml-schema.md) | [Next Tasks](../../release-orchestration/api-reference/tasks.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.