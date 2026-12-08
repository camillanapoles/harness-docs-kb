---
title: "releases"
path: /release-orchestration/api-reference/releases.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Create Ad Hoc ReleaseDirect link to heading(post-release-adhoc)

post

Create an ad hoc release with a linked orchestration process, bypassing the standard release group cadence.

Query parameters

orgIdentifier string Optional

Organisation Identifier

projectIdentifier string Optional

Project Identifier

Header parameters

Harness-Account string Required

Account Identifier

Body

autoExecuteOnSchedule boolean Optional

Automatically execute this ad hoc release when its expected start time arrives. Defaults to true when omitted.

Default: `true`

color string Optional

Hex color code for the release

description string Optional

Optional description

expectedEndTs integer Required

Expected end timestamp in milliseconds

expectedStartTs integer Required

Expected start timestamp in milliseconds

identifier string Required

Unique identifier for the ad hoc release

name string Required

Name of the ad hoc release

processGitBranch string Optional

Git branch used to read the orchestration process definition for this release. Required when the process is stored in Git.

processIdentifier string Required

Identifier of the orchestration process

processInputIdentifier string Optional

Identifier of the orchestration process input \(optional\)

version string Required

Version of the ad hoc release

Responses

201

Ad hoc release created successfully

application/json

id string Required

ID of the created release

Identifier of the created release

400

Error Response body

403

404

409

500

post/release/adhoc

```
POST /api/release/adhoc HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 282

{
 "autoExecuteOnSchedule": true,
 "color": "text",
 "description": "text",
 "expectedEndTs": 1,
 "expectedStartTs": 1,
 "identifier": "text",
 "name": "text",
 "processGitBranch": "text",
 "processIdentifier": "text",
 "processInputIdentifier": "text",
 "tags": {
  "ANY_ADDITIONAL_PROPERTY": "text"
 },
 "version": "text"
}
```
```
{
 "id": "text",
 "identifier": "text"
}
```
### Fetch Release Activities Day WiseDirect link to heading(get-release-calendar-releaseid-activities)

get

Fetch a list of activities based on the startTime, endTime and release Id for a day view

Path parameters

releaseId string Required

startTs integer Required

endTs integer Required

limit number · max: 500 Optional

The number of records expected

Default: `500`

cursor string Optional

Cursor Based Pagination

200

Successful response

last boolean Required

get/release/calendar/\{releaseId\}/activities

```
GET /api/release/calendar/{releaseId}/activities?startTs=1&endTs=1 HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "activities": [
  {
   "accountId": "text",
   "id": "text",
   "orgIdentifier": "text",
   "pipelineIdentifier": "text",
   "pipelineName": "text",
   "planExecutionId": "text",
   "projectIdentifier": "text",
   "stageInfo": {
    "endTs": 1,
    "identifier": "text",
    "info": {
     "artifactDisplayName": "text",
     "envId": "text",
     "envName": "text",
     "serviceId": "text",
     "serviceName": "text"
    },
    "name": "text",
    "stageExecutionId": "text",
    "stageNodeId": "text",
    "startTs": 1,
    "status": "ABORTED",
    "type": "CD"
   },
   "stepInfo": {
    "endTs": 1,
    "identifier": "text",
    "info": {
     "approvalAction": "text",
     "approvedAt": 1,
     "approvedByEmail": "text",
     "approvedByName": "text",
     "comments": "text",
     "issueType": "text",
     "jiraUrl": "text",
     "ticketStatus": "text"
    },
    "name": "text",
    "stageExecutionId": "text",
    "stageNodeId": "text",
    "startTs": 1,
    "status": "ABORTED",
    "stepExecutionId": "text",
    "type": "HarnessApproval"
   },
   "triggeredBy": {
    "avatar": "text",
    "email": "text",
    "id": "text",
    "name": "text",
    "triggerType": "MANUAL"
   },
   "type": "stage"
  }
 ],
 "last": true,
 "nextRequest": {
  "cursor": "text",
  "limit": 1
 }
}
```
### List Releases with PaginationDirect link to heading(post-release-list)

Fetch paginated list of releases with sorting support. Uses standard page/size pagination instead of cursor-based.

page integer Optional

size integer Optional

sort string\[\]Optional

Sort parameters as an array. Format: `[field_name, direction]` where direction is `asc` or `desc`.
Supported fields: `start_ts`, `startTs`, `end_ts`, `endTs`, `last_updated_at`, `lastUpdatedAt`, `created_at`, `createdAt`, `name`, `identifier`, `status`, `type`.
When used in query params, use format: `sort=field_name&sort=direction` \(e.g., `sort=start_ts&sort=desc`\).

Example: `{"value":["created_at","asc"]}`

Expected start time in milliseconds \(Unix timestamp\)

Expected end time in milliseconds \(Unix timestamp\)

searchTerm string Optional

Optional search string to filter releases by name.

releaseGroupIds string\[\]Optional

Optional list of release group IDs to filter by

type string · enum Optional

Optional release type filter \(Orchestration or Tracking\)

Possible values:

source string · enum Optional

Optional release source filter \(ADHOC or RECURRING\)

Paginated list of releases

empty boolean Required

Whether the page is empty

first boolean Required

Whether this is the first page

Whether this is the last page

number integer Required

Current page number \(zero-indexed\)

numberOfElements integer Required

Number of elements in current page

size integer Required

Page size

totalElements integer · int64 Required

Total number of releases

totalPages integer Required

Total number of pages

post/release/list

```
POST /api/release/list?expectedStartTs=1&expectedEndTs=1 HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 64

{
 "scopes": [
  {
   "orgIdentifier": "text",
   "projectIdentifier": "text"
  }
 ]
}
```
```
{
 "content": [
  {
   "actualEndTs": 1,
   "actualStartTs": 1,
   "color": "text",
   "createdAt": 1,
   "createdBy": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "expectedEndTs": 1,
   "expectedStartTs": 1,
   "hasConflict": true,
   "id": "text",
   "identifier": "text",
   "lastUpdatedAt": 1,
   "lastUpdatedBy": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "name": "text",
   "processGitBranch": "text",
   "processIdentifier": "text",
   "processInputIdentifier": "text",
   "releaseGroupId": "text",
   "source": "ADHOC",
   "status": "Running",
   "triggeredBy": {
    "avatar": "text",
    "email": "text",
    "id": "text",
    "name": "text",
    "triggerType": "MANUAL"
   },
   "version": "text"
  }
 ],
 "empty": true,
 "first": true,
 "last": true,
 "number": 1,
 "numberOfElements": 1,
 "pageable": {
  "offset": 1,
  "pageNumber": 1,
  "pageSize": 1,
  "paged": true,
  "sort": {
   "empty": true,
   "sorted": true,
   "unsorted": true
  },
  "unpaged": true
 },
 "size": 1,
 "sort": {
  "empty": true,
  "sorted": true,
  "unsorted": true
 },
 "totalElements": 1,
 "totalPages": 1
}
```
### Fetch Release SummaryDirect link to heading(post-release-summary)

Fetch a list of releases based on the specified time ranges, optional filters, and search query.

Returns a list of releaseEntities

last boolean Optional

post/release/summary

```
POST /api/release/summary HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 133

{
 "scopes": [
  {
   "orgIdentifier": "text",
   "projectIdentifier": "text"
  }
 ],
 "timeRanges": [
  {
   "cursor": "text",
   "endTime": 1,
   "limit": 1,
   "startTime": 1
  }
 ]
}
```
```
{
 "last": true,
 "nextRequest": [
  {
   "cursor": "text",
   "endTime": 1,
   "limit": 1,
   "startTime": 1
  }
 ],
 "releases": [
  {
   "actualEndTs": 1,
   "actualStartTs": 1,
   "color": "text",
   "createdAt": 1,
   "createdBy": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "expectedEndTs": 1,
   "expectedStartTs": 1,
   "hasConflict": true,
   "id": "text",
   "identifier": "text",
   "lastUpdatedAt": 1,
   "lastUpdatedBy": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "name": "text",
   "processGitBranch": "text",
   "processIdentifier": "text",
   "processInputIdentifier": "text",
   "releaseGroupId": "text",
   "source": "ADHOC",
   "status": "Running",
   "triggeredBy": {
    "avatar": "text",
    "email": "text",
    "id": "text",
    "name": "text",
    "triggerType": "MANUAL"
   },
   "version": "text"
  }
 ]
}
```
### Fetch Release InformationDirect link to heading(get-release-releaseid)

Gets the release information for a given release

Response for the single release information

yaml string Required

get/release/\{releaseId\}

```
GET /api/release/{releaseId} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "parentReleases": [
  {
   "activityIdentifier": "text",
   "activityName": "text",
   "id": "text",
   "identifier": "text",
   "processIdentifier": "text",
   "processName": "text"
  }
 ],
 "releaseInfo": {
  "actualEndTs": 1,
  "actualStartTs": 1,
  "color": "text",
  "createdAt": 1,
  "createdBy": {
   "email": "text",
   "identifier": "text",
   "name": "text"
  },
  "expectedEndTs": 1,
  "expectedStartTs": 1,
  "hasConflict": true,
  "id": "text",
  "identifier": "text",
  "lastUpdatedAt": 1,
  "lastUpdatedBy": {
   "email": "text",
   "identifier": "text",
   "name": "text"
  },
  "name": "text",
  "processGitBranch": "text",
  "processIdentifier": "text",
  "processInputIdentifier": "text",
  "releaseGroupId": "text",
  "source": "ADHOC",
  "status": "Running",
  "triggeredBy": {
   "avatar": "text",
   "email": "text",
   "id": "text",
   "name": "text",
   "triggerType": "MANUAL"
  },
  "version": "text"
 },
 "yaml": "text"
}
```
### Update a single releaseDirect link to heading(put-release-releaseid)

put

duration string Required

processIdentifier string Optional

Identifier of the orchestration process input

Response for updating releases

put/release/\{releaseId\}

```
PUT /api/release/{releaseId} HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 104

{
 "duration": "text",
 "processIdentifier": "text",
 "processInputIdentifier": "text",
 "startTs": 1,
 "yaml": "text"
}
```
```
{
 "id": "text",
 "yaml": "text"
}
```
### Delete ReleaseDirect link to heading(delete-release-releaseid)

delete

Delete a release. For ADHOC releases, deletes both the release and its stub release group. For RECURRING releases, deletes only the release. The identifier can be either the slug\_id or UUID of the release. Only releases in Scheduled or InputWaiting state can be deleted. Cannot delete releases in Running or Paused states.

204

Release deleted successfully

```
No content
```
delete/release/\{releaseId\}

```
DELETE /api/release/{releaseId} HTTP/1.1
Harness-Account: text
Accept: */*
```
### Execute Action on ReleaseDirect link to heading(post-release-releaseid-action)

Executes an action on a release \(e.g., abort\)

Unique identifier for the release

action string · enum Required

Action to perform on the release

message string Required

Message explaining the reason for the action \(e.g., why the release is being aborted\)

Example: `Production issue detected - rolling back due to memory leak`

Release action executed successfully

ID of the release

interruptedExecutionId string Optional

ID of the execution that was interrupted

status string Required

New status of the release

post/release/\{releaseId\}/action

```
POST /api/release/{releaseId}/action HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 90

{
 "action": "Abort",
 "message": "Production issue detected - rolling back due to memory leak"
}
```
```
{
 "id": "text",
 "interruptedExecutionId": "text",
 "status": "text"
}
```
### Fetch Release ActivitiesDirect link to heading(get-release-releaseid-activities)

Fetch a list of activities based on the startTime, endTime and release Id.

status string\[\]Optional

get/release/\{releaseId\}/activities

```
GET /api/release/{releaseId}/activities?startTs=1&endTs=1 HTTP/1.1
Harness-Account: text
Accept: */*
```
### Fetch approvals activity for a releaseDirect link to heading(get-release-releaseid-approvals)

Release Approvals Details

totalElements integer Required

get/release/\{releaseId\}/approvals

```
GET /api/release/{releaseId}/approvals HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "approvalInfo": {
    "approvedAt": 1,
    "approvedBy": {
     "email": "text",
     "name": "text"
    },
    "comments": "text"
   },
   "name": "text",
   "nodeExecutionId": "text",
   "orgIdentifier": "text",
   "pipelineIdentifier": "text",
   "pipelineName": "text",
   "planExecutionId": "text",
   "projectIdentifier": "text",
   "runSequenceId": 1,
   "status": "ABORTED",
   "type": "HarnessApproval"
  }
 ],
 "empty": true,
 "first": true,
 "last": true,
 "number": 1,
 "numberOfElements": 1,
 "pageable": {
  "offset": 1,
  "pageNumber": 1,
  "pageSize": 1,
  "paged": true,
  "sort": {
   "empty": true,
   "sorted": true,
   "unsorted": true
  },
  "unpaged": true
 },
 "size": 1,
 "sort": {
  "empty": true,
  "sorted": true,
  "unsorted": true
 },
 "totalElements": 1,
 "totalPages": 1
}
```
### Environment Dashbaord for a releaseDirect link to heading(get-release-releaseid-environmentdashboard)

Gets the environment dashboard for the given release

environmentIdentifiers string\[\]Optional

List of environment identifiers

infrastructureIdentifiers string\[\]Optional

List of infrastructure identifiers

Response for the environment dashboard screen

401

get/release/\{releaseId\}/environmentDashboard

```
GET /api/release/{releaseId}/environmentDashboard HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "environments": [
  {
   "clusters": [
    {
     "agentIdentifier": "text",
     "clusterIdentifier": "text",
     "infraIdentifier": "text",
     "infraName": "text",
     "services": [
      {
       "artifactVersion": "text",
       "identifier": "text",
       "name": "text",
       "orgIdentifier": "text",
       "projectIdentifier": "text",
       "scope": "account"
      }
     ]
    }
   ],
   "identifier": "text",
   "infrastructures": [
    {
     "identifier": "text",
     "name": "text",
     "services": [
      {
       "artifactVersion": "text",
       "identifier": "text",
       "name": "text",
       "orgIdentifier": "text",
       "projectIdentifier": "text",
       "scope": "account"
      }
     ]
    }
   ],
   "name": "text",
   "orgIdentifier": "text",
   "projectIdentifier": "text",
   "scope": "account",
   "type": "PreProduction"
  }
 ]
}
```
### Fetch the list of environments for releaseDirect link to heading(get-release-releaseid-environments)

Api to fetch the list of environments for release

Next token for fetching the environment

Optional variable to filter environments based on the given prefix

200 Success

get/release/\{releaseId\}/environments

```
GET /api/release/{releaseId}/environments HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "environments": [
  {
   "identifier": "text",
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
### Trigger Subprocess from TaskDirect link to heading(post-release-releaseid-subprocess-trigger)

Triggers a subprocess release from a task within the specified release

task\_id string Required

The user\_reference\_id of the task that triggers the subprocess

Response of subprocess trigger API

activityExecutionId string Required

ID of the newly created activity execution

post/release/\{releaseId\}/subprocess/trigger

```
POST /api/release/{releaseId}/subprocess/trigger?task_id=text HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 145

{
 "subprocessInfo": {
  "output": {
   "ANY_ADDITIONAL_PROPERTY": "text"
  },
  "processIdentifier": "text",
  "processInputIdentifier": "text",
  "releaseInput": "text"
 }
}
```
```
{
 "activityExecutionId": "text"
}
```
### Fetch Release TasksDirect link to heading(get-release-releaseid-tasks)

Fetch a paginated list of tasks from Manual Activities for a release with cursor-based pagination and optional status filtering.

Release ID

Successful response for release tasks

Whether this is the last page of results

get/release/\{releaseId\}/tasks

```
GET /api/release/{releaseId}/tasks HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "last": true,
 "nextRequest": {
  "cursor": "text",
  "limit": 1
 },
 "tasks": [
  {
   "actualDuration": "text",
   "createdAt": 1,
   "description": "text",
   "execute": {
    "processes": "all"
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
   "userGroups": "text"
  }
 ]
}
```
| [Previous Release Groups](../../release-orchestration/api-reference.md) | [Next Orchestration Processes](../../release-orchestration/api-reference/orchestration-processes.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.