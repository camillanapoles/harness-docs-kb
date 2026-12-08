---
title: "process-executions"
path: /release-orchestration/api-reference/process-executions.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Get Process ExecutionDirect link to heading(get-orchestration-process-execution-executionid)

get

Retrieve a process execution by ID, including persisted execution status.

Path parameters

executionId string Required

Process execution ID \(from execute response or execution history\)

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

Process execution retrieved successfully

application/json

Response for GET /orchestration/process/execution/\{executionId\}.

yaml string Required

Process YAML snapshot persisted at execution start \(includes runtime UUIDs\)

400

Error Response body

403

404

500

get/orchestration/process/execution/\{executionId\}

```
GET /api/orchestration/process/execution/{executionId} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "executionInfo": {
  "accountIdentifier": "text",
  "executionId": "text",
  "executionType": "RELEASE",
  "orgIdentifier": "text",
  "processIdentifier": "text",
  "projectIdentifier": "text",
  "startTs": 1,
  "status": "Running",
  "triggeredBy": {
   "avatar": "text",
   "email": "text",
   "id": "text",
   "name": "text",
   "triggerType": "MANUAL"
  }
 },
 "yaml": "text"
}
```
### Get Latest Process Execution Input by Slug IDDirect link to heading(get-orchestration-process-execution-executionid-input)

Retrieve the latest release input YAML for a process-on-the-go execution by slug ID.

Process execution slug ID \(from execute response or execution history\)

Process execution input retrieved successfully

Response for GET /orchestration/process/execution/\{executionId\}/Input.

process\_execution\_id string Required

Process execution slug ID

YAML content of the process execution input

get/orchestration/process/execution/\{executionId\}/Input

```
GET /api/orchestration/process/execution/{executionId}/Input HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "process_execution_id": "text",
 "yaml": "text"
}
```
### Execute Action on Process ExecutionDirect link to heading(post-orchestration-process-execution-executionid-action)

post

Execute an action on a process execution. Currently only Abort is supported.

Body

action string · enum Required

Action to perform on the process execution

Possible values:

message string Required

Message explaining the reason for the action \(e.g., why the process execution is being aborted\)

Example: `Production issue detected - aborting process execution`

Action executed successfully

Result status

post/orchestration/process/execution/\{executionId\}/action

```
POST /api/orchestration/process/execution/{executionId}/action HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 85

{
 "action": "Abort",
 "message": "Production issue detected - aborting process execution"
}
```
```
{
 "status": "text"
}
```
### Get Process Execution Activities \(Paginated\)Direct link to heading(get-orchestration-process-execution-executionid-activity-list)

Retrieve paginated list of activities for a process execution.

page integer Optional

size integer Optional

sort string\[\]Optional

Sort parameters as an array. Format: `[field_name, direction]` where direction is `asc` or `desc`.
Supported fields: `start_ts`, `startTs`, `end_ts`, `endTs`, `last_updated_at`, `lastUpdatedAt`, `created_at`, `createdAt`, `name`, `identifier`, `status`, `type`.
When used in query params, use format: `sort=field_name&sort=direction` \(e.g., `sort=start_ts&sort=desc`\).

Example: `{"value":["created_at","asc"]}`

searchTerm string Optional

Search term to filter activities

Filter by phase execution ID

status string\[\]Optional

Filter activities by status

Paginated orchestration execution activities

empty boolean Required

Whether the current page is empty

first boolean Required

Whether this is the first page

last boolean Required

Whether this is the last page

number integer Required

Current page number \(0-indexed\)

numberOfElements integer Required

Number of items in the current page

size integer Required

Number of items per page

totalElements integer Required

Total number of activities across all pages

totalPages integer Required

Total number of pages

get/orchestration/process/execution/\{executionId\}/activity/list

```
GET /api/orchestration/process/execution/{executionId}/activity/list HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "activityExecutionId": "text",
   "endTs": 1,
   "failureInfo": {
    "code": "text",
    "msg": "text"
   },
   "group_type": "SINGLE",
   "identifier": "text",
   "manual": {
    "taskCount": 1
   },
   "name": "text",
   "phaseExecutionId": "text",
   "phaseIdentifier": "text",
   "phaseName": "text",
   "pipeline": {
    "executionId": "text",
    "identifier": "text"
   },
   "processExecutionId": "text",
   "retryId": "text",
   "retryIndex": 1,
   "rootReleaseId": "text",
   "startTs": 1,
   "status": "SCHEDULED",
   "subprocess": {
    "identifier": "text",
    "releaseId": "text"
   },
   "triggerInfo": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "type": "PIPELINE"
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
### Get Process Execution Activities by PhaseDirect link to heading(get-orchestration-process-execution-executionid-phase-phaseidentifier-activities)

Retrieve all activities for a specific process execution and phase.

Process execution ID or slug \(from execute response or execution history\)

phaseIdentifier string Required

The identifier of the phase

The ID of the phase execution

parentExecutionId string Optional

The activity execution ID of the parent \(loop container\) to fetch child iterations for

Orchestration execution phase activities for graph view

phase\_execution\_id string Optional

ID of the phase execution

process\_execution\_id string Optional

ID or slug of the process execution

release\_id string Optional

ID of the release

total\_running\_activities integer Required

Total number of currently running activities

get/orchestration/process/execution/\{executionId\}/phase/\{phaseIdentifier\}/activities

```
GET /api/orchestration/process/execution/{executionId}/phase/{phaseIdentifier}/activities HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "activities": [
  {
   "activity_execution_id": "text",
   "depends_on": [
    "text"
   ],
   "description": "text",
   "end_ts": 1,
   "failureInfo": {
    "code": "text",
    "msg": "text"
   },
   "group_type": "SINGLE",
   "identifier": "text",
   "name": "text",
   "pipeline": {
    "executionId": "text",
    "identifier": "text"
   },
   "retry_index": 1,
   "start_ts": 1,
   "status": "SCHEDULED",
   "subprocess": {
    "identifier": "text",
    "releaseId": "text"
   },
   "yaml": "text"
  }
 ],
 "phase_execution_id": "text",
 "process_execution_id": "text",
 "release_id": "text",
 "total_running_activities": 1
}
```
### Get Process Execution PhasesDirect link to heading(get-orchestration-process-execution-executionid-phases)

Retrieve all phases for a specific process execution.

Filter phases by status \(can specify multiple statuses\)

The phase execution ID of the parent \(loop container\) to fetch child iterations for

Successfully retrieved phases

Response containing phases for a release or process execution

ID of the process execution

release\_id string Required

ID of the release or process execution

total\_running\_phases integer Required

Total number of currently running phases

get/orchestration/process/execution/\{executionId\}/phases

```
GET /api/orchestration/process/execution/{executionId}/phases HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "phases": [
  {
   "activityCounts": {
    "manual": {
     "running": 0,
     "userAction": 0
    },
    "pipeline": {
     "running": 0,
     "userAction": 0
    },
    "subprocess": {
     "running": 0,
     "userAction": 0
    }
   },
   "completed_activities": 1,
   "depends_on": [
    "text"
   ],
   "description": "text",
   "end_ts": 1,
   "failureInfo": {
    "code": "text",
    "msg": "text"
   },
   "group_type": "SINGLE",
   "identifier": "text",
   "is_restartable": true,
   "name": "text",
   "owners": [
    "text"
   ],
   "parent_execution_id": "text",
   "phase_execution_id": "text",
   "promote": {
    "catalogs": [
     "text"
    ],
    "environment": {
     "id": "text",
     "name": "text",
     "ref": "text",
     "type": "text"
    },
    "latestPromotion": {
     "bundle": 1,
     "catalog": "text",
     "createdAt": 1,
     "createdBy": {
      "email": "text",
      "userName": "text"
     },
     "deploymentStatus": "text",
     "environment": {
      "id": "text",
      "name": "text",
      "ref": "text",
      "type": "text"
     },
     "finishedAt": 1,
     "id": "text",
     "phaseExecutionId": "text",
     "phaseIdentifier": "text",
     "processExecutionId": "text",
     "releaseId": "text",
     "status": "RUNNING"
    },
    "ranWith": [
     {
      "bundleNumber": 1,
      "catalogIdentifier": "text",
      "components": [
       {
        "component": "text",
        "kind": "text",
        "type": "text",
        "version": "text"
       }
      ],
      "promoted": true
     }
    ],
    "waiting": true
   },
   "retry_index": 1,
   "start_ts": 1,
   "status": "SCHEDULED",
   "total_activities": 1
  }
 ],
 "process_execution_id": "text",
 "release_id": "text",
 "total_running_phases": 1
}
```
### Trigger Subprocess from Task \(Process Execution\)Direct link to heading(post-orchestration-process-execution-executionid-subprocess-trigger)

Triggers a subprocess from a manual task within a process-native execution \(on-the-go / direct process execution\).

task\_id string Required

The user\_reference\_id of the task that triggers the subprocess

Response of subprocess trigger API

activityExecutionId string Required

ID of the newly created activity execution

post/orchestration/process/execution/\{executionId\}/subprocess/trigger

```
POST /api/orchestration/process/execution/{executionId}/subprocess/trigger?task_id=text HTTP/1.1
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
| [Previous Artifact Tracker](../../release-orchestration/api-reference/artifact-tracker.md) | [Next Orchestration Process Blueprints](../../release-orchestration/api-reference/orchestration-process-blueprints.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.