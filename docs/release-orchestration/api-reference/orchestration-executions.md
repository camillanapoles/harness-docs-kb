---
title: "orchestration-executions"
path: /release-orchestration/api-reference/orchestration-executions.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Get Activity Execution InputsDirect link to heading(get-orchestration-execution-activity-activityid-input)

get

Retrieve input values for a specific activity execution

Path parameters

activityId string Required

The activity execution ID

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

Response containing list of activity execution input values

application/json

400

Error Response body

403

404

500

get/orchestration/execution/activity/\{activityId\}/input

```
GET /api/orchestration/execution/activity/{activityId}/input HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "inputs": [
  {
   "metadata": {
    "ANY_ADDITIONAL_PROPERTY": "anything"
   },
   "name": "text",
   "optional": true,
   "readOnly": true,
   "type": "string",
   "value": "text"
  }
 ]
}
```
### Submit Activity Execution OutputsDirect link to heading(post-orchestration-execution-activity-activityid-output)

post

Submit outputs for a manual activity execution that is waiting for outputs

Body

Outputs accepted

```
No content
```
409

422

post/orchestration/execution/activity/\{activityId\}/output

```
POST /api/orchestration/execution/activity/{activityId}/output HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 98

### Perform a phase action \(resume or restart\)Direct link to heading(post-orchestration-execution-phase-phaseexecutionid-action)

Process actions for a paused phase. 'resume' advances the DAG; 'restart' re-runs with changed inputs.

The ID of the phase execution

action string · enum Required

The action to perform on the paused phase. 'resume' proceeds the DAG; 'restart' re-runs the phase \(optionally with changed inputs\).

Possible values:

Successful phase action response

action string Optional

The action that was performed

post/orchestration/execution/phase/\{phaseExecutionId\}/action

```
POST /api/orchestration/execution/phase/{phaseExecutionId}/action HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 77

{
"action": "resume",
"inputs": [
{
"name": "text",
"type": "string",
"value": "text"
}
]
}
```
```
{
"action": "text",
"phaseExecutionId": "text"
}
```
### Get artifact update availability for a paused phaseDirect link to heading(get-orchestration-execution-phase-phaseexecutionid-artifact-updates)

For a paused phase, compares the tag stored in each release-artifact input against the latest ingested tag for that service mapping. Returns a list of inputs where a newer tag is available.

Artifact update availability for a paused phase

hasUpdates boolean Required

True if at least one release-artifact input has a newer tag available

get/orchestration/execution/phase/\{phaseExecutionId\}/artifact-updates

```
GET /api/orchestration/execution/phase/{phaseExecutionId}/artifact-updates HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"hasUpdates": true,
"updates": [
{
"currentTag": "text",
"inputName": "text",
"latestTag": "text",
"serviceMappingIdentifier": "text"
}
]
}
```
### Get Activity Execution OutputsDirect link to heading(get-orchestration-execution-release-releaseid-phase-phaseidentifier-activity-activityidentifier-outp)

Retrieve output values for a specific activity execution

The ID of the release

phaseIdentifier string Required

The identifier of the phase

activityIdentifier string Required

The identifier of the activity

activityExecutionId string Optional

The ID of the activity execution

Response containing list of phase execution output values

get/orchestration/execution/release/\{releaseId\}/phase/\{phaseIdentifier\}/activity/\{activityIdentifier\}/output

```
GET /api/orchestration/execution/release/{releaseId}/phase/{phaseIdentifier}/activity/{activityIdentifier}/output HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"outputs": [
{
"description": "text",
"items": "string",
"name": "text",
"type": "string",
"value": "text"
}
]
}
```
### Get Activity Execution Outputs \(v2\)Direct link to heading(get-orchestration-execution-release-releaseid-phase-phaseidentifier-activity-activityidentifier-outp-1)

Retrieve grouped output values for a specific activity execution \(v2 format\)

Response containing grouped output values \(v2\)

get/orchestration/execution/release/\{releaseId\}/phase/\{phaseIdentifier\}/activity/\{activityIdentifier\}/output/v2

```
GET /api/orchestration/execution/release/{releaseId}/phase/{phaseIdentifier}/activity/{activityIdentifier}/output/v2 HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"values": [
{
"output": [
{
"name": "text",
"value": "text"
}
]
}
]
}
```
### Get Activity Retry History By IdentifiersDirect link to heading(get-orchestration-execution-release-releaseid-phase-phaseidentifier-activity-activityidentifier-retr)

Retrieve the retry history for a specific activity by release ID, phase identifier, and activity identifier

cursor string Optional

Cursor Based Pagination

limit number · max: 500 Optional

The number of records expected

Default: `500`

maxRetryIndex integer Optional

Maximum retry index to include \(optional filter\)

Successfully retrieved activity retry history

Response containing the retry history for an activity execution

last boolean Required

Whether this is the last page of results

get/orchestration/execution/release/\{releaseId\}/phase/\{phaseIdentifier\}/activity/\{activityIdentifier\}/retry-history

```
GET /api/orchestration/execution/release/{releaseId}/phase/{phaseIdentifier}/activity/{activityIdentifier}/retry-history HTTP/1.1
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
"retries": [
{
"activityExecutionId": "text",
"activityName": "text",
"canRetry": true,
"createdAt": 1,
"endTs": 1,
"failureInfo": {
"code": "text",
"msg": "text"
},
"identifier": "text",
"phaseId": "text",
"pipeline": {
"executionId": "text",
"identifier": "text"
},
"retryIndex": 1,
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
"yaml": "text"
}
]
}
```
### Get Phase Execution InputsDirect link to heading(get-orchestration-execution-release-releaseid-phase-phaseidentifier-input)

Retrieve input values for a specific phase execution. If phaseExecutionId is provided it is used directly; otherwise the latest execution for the given release/phase is returned.

The ID of the phase execution \(optional fast-path\)

get/orchestration/execution/release/\{releaseId\}/phase/\{phaseIdentifier\}/input

```
GET /api/orchestration/execution/release/{releaseId}/phase/{phaseIdentifier}/input HTTP/1.1
Harness-Account: text
Accept: */*
```
### Get Phase Execution OutputsDirect link to heading(get-orchestration-execution-release-releaseid-phase-phaseidentifier-output)

Retrieve output values for a specific phase execution

get/orchestration/execution/release/\{releaseId\}/phase/\{phaseIdentifier\}/output

```
GET /api/orchestration/execution/release/{releaseId}/phase/{phaseIdentifier}/output HTTP/1.1
Harness-Account: text
Accept: */*
```
### Get Phase Execution Outputs \(v2\)Direct link to heading(get-orchestration-execution-release-releaseid-phase-phaseidentifier-output-v2)

Retrieve grouped output values for a specific phase execution \(v2 format\)

get/orchestration/execution/release/\{releaseId\}/phase/\{phaseIdentifier\}/output/v2

```
GET /api/orchestration/execution/release/{releaseId}/phase/{phaseIdentifier}/output/v2 HTTP/1.1
Harness-Account: text
Accept: */*
```
### Get Phase Retry History By IdentifiersDirect link to heading(get-orchestration-execution-release-releaseid-phase-phaseidentifier-retry-history)

Retrieve the retry history for a specific phase by release ID and phase identifier

Successfully retrieved phase retry history

Response containing the retry history for a phase execution

get/orchestration/execution/release/\{releaseId\}/phase/\{phaseIdentifier\}/retry-history

```
GET /api/orchestration/execution/release/{releaseId}/phase/{phaseIdentifier}/retry-history HTTP/1.1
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
"retries": [
{
"createdAt": 1,
"endTs": 1,
"identifier": "text",
"phaseExecutionId": "text",
"phaseName": "text",
"retryIndex": 1,
"startTs": 1,
"status": "SCHEDULED",
"statusInfo": {
"code": "text",
"msg": "text"
}
}
]
}
```
### Get Latest Release Input by Release IDDirect link to heading(get-orchestration-execution-releaseinput-releaseid)

Retrieve the latest release input for a specific release ID

Successfully retrieved release input

process\_execution\_id string Required

ID of the process execution

release\_id string Required

ID of the release

yaml string Required

YAML content of the release input

get/orchestration/execution/releaseInput/\{releaseId\}

```
GET /api/orchestration/execution/releaseInput/{releaseId} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"process_execution_id": "text",
"release_id": "text",
"yaml": "text"
}
```
### Start Release ExecutionDirect link to heading(post-orchestration-execution-startrelease-id)

Start a new release execution for the given identifier

id string Required

Unique id of the release to execute

releaseInputYaml string Required

YAML configuration for release input

Execution started successfully

Response for starting a release or process execution

executionId string Optional

Navigation slug for the started process execution \(on-the-go process execute only\)

identifier string Required

Identifier of the started release or orchestration process

YAML content of the release or execution input

post/orchestration/execution/startRelease/\{id\}

```
POST /api/orchestration/execution/startRelease/{id} HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 27

{
"releaseInputYaml": "text"
}
```
```
{
"executionId": "text",
"governanceMetadata": {
"accountId": "text",
"action": "text",
"created": "text",
"deny": true,
"details": [
{
"accountId": "text",
"created": "text",
"deny": true,
"description": "text",
"identifier": "text",
"orgId": "text",
"policyMetadata": [
{
"accountId": "text",
"created": "text",
"denyMessages": [
"text"
],
"error": "text",
"identifier": "text",
"orgId": "text",
"policyId": "text",
"policyName": "text",
"projectId": "text",
"severity": "text",
"status": "text",
"updated": "text"
}
],
"policySetId": "text",
"policySetName": "text",
"projectId": "text",
"status": "text"
}
],
"entity": "text",
"id": "text",
"message": "text",
"orgId": "text",
"projectId": "text",
"status": "text",
"timestamp": "text",
"type": "text"
},
"identifier": "text",
"yaml": "text"
}
```
### Update Task CommentDirect link to heading(put-orchestration-execution-task-comment-commentid)

put

Update an existing task comment

commentId string Required

ID of the comment to update

comment string Required

The updated comment text

Response for successful task comment update

UUID of the updated comment

put/orchestration/execution/task/comment/\{commentId\}

```
PUT /api/orchestration/execution/task/comment/{commentId} HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 18

{
"comment": "text"
}
```
```
{
"commentId": "text"
}
```
### Delete Task CommentDirect link to heading(delete-orchestration-execution-task-comment-commentid)

delete

Delete a specific task comment

ID of the comment to delete

204

Comment deleted successfully

delete/orchestration/execution/task/comment/\{commentId\}

```
DELETE /api/orchestration/execution/task/comment/{commentId} HTTP/1.1
Harness-Account: text
Accept: */*
```
### Create Task CommentDirect link to heading(post-orchestration-execution-task-taskexecutionid-comment)

Create a new comment for a specific execution task

taskExecutionId string Required

ID of the execution task

The comment text

Response for successful task comment creation

UUID of the created comment

post/orchestration/execution/task/\{taskExecutionId\}/comment

```
POST /api/orchestration/execution/task/{taskExecutionId}/comment HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 18

### Get Task Comments SummaryDirect link to heading(get-orchestration-execution-task-taskexecutionid-comment-summary)

Retrieve a cursor based paginated list of comments for a specific execution task

Paginated list of task comments

Paginated response containing task comments

get/orchestration/execution/task/\{taskExecutionId\}/comment/summary

```
GET /api/orchestration/execution/task/{taskExecutionId}/comment/summary HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "comments": [
  {
   "comment": "text",
   "commentId": "text",
   "commentedBy": {
    "email": "text",
    "name": "text"
   },
   "createdAt": 1,
   "isEdited": true,
   "lastUpdatedAt": 1
  }
 ],
 "last": true,
 "nextRequest": {
  "cursor": "text",
  "limit": 1
 }
}
```
### Update Execution Task MetadataDirect link to heading(put-orchestration-execution-task-taskexecutionid-metadata)

Update the metadata \(name and description\) of a specific execution task

description string Optional

Updated description for the task

name string Optional

Updated name for the task

Response for successful task metadata update

UUID of the updated task

put/orchestration/execution/task/\{taskExecutionId\}/metadata

```
PUT /api/orchestration/execution/task/{taskExecutionId}/metadata HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 36

{
 "description": "text",
 "name": "text"
}
```
```
{
 "taskExecutionId": "text"
}
```
### Update Execution Task StatusDirect link to heading(put-orchestration-execution-task-taskexecutionid-status)

Update the status of a specific execution task

status string · enum Required

Current status of the execution task

Response for successful task status update

put/orchestration/execution/task/\{taskExecutionId\}/status

```
PUT /api/orchestration/execution/task/{taskExecutionId}/status HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 17

{
 "status": "TODO"
}
```
```
{
 "status": "TODO",
 "taskExecutionId": "text"
}
```
### Get Activities by Release and Phase IDDirect link to heading(get-orchestration-execution-releaseid-phase-phaseidentifier-activities)

Retrieve all activities for a specific release and phase execution. If no activities exist in the database, it will fetch them from the phase YAML configuration.

The identifier of the phase execution

status string\[\]Optional

parentExecutionId string Optional

The activity execution ID of the parent \(loop container\) to fetch child iterations for

Orchestration execution phase activities for graph view

phase\_execution\_id string Optional

ID of the phase execution

process\_execution\_id string Optional

ID or slug of the process execution

release\_id string Optional

total\_running\_activities integer Required

Total number of currently running activities

get/orchestration/execution/\{releaseId\}/phase/\{phaseIdentifier\}/activities

```
GET /api/orchestration/execution/{releaseId}/phase/{phaseIdentifier}/activities HTTP/1.1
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
### Get Orchestration Execution Tasks by ActivityDirect link to heading(get-orchestration-execution-releaseid-phase-phaseidentifier-activity-activityidentifier-tasks)

Retrieve all orchestration execution tasks for a specific activity in a release phase

Response containing list of execution tasks

get/orchestration/execution/\{releaseId\}/phase/\{phaseIdentifier\}/activity/\{activityIdentifier\}/tasks

```
GET /api/orchestration/execution/{releaseId}/phase/{phaseIdentifier}/activity/{activityIdentifier}/tasks HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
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
### Get Phases by Release IDDirect link to heading(get-orchestration-execution-releaseid-phases)

Retrieve all phases for a specific release. Returns phase details including their YAML configurations.

Filter phases by status \(can specify multiple statuses\)

The phase execution ID of the parent \(loop container\) to fetch child iterations for

Successfully retrieved phases

Response containing phases for a release or process execution

ID of the release or process execution

total\_running\_phases integer Required

Total number of currently running phases

get/orchestration/execution/\{releaseId\}/phases

```
GET /api/orchestration/execution/{releaseId}/phases HTTP/1.1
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
### Get Activity Execution DetailDirect link to heading(get-orchestration-release-releaseid-phase-phaseidentifier-activity-activityidentifier)

Retrieve detailed information about an activity execution including phase info, yaml, and pipeline/subprocess execution details. If activityExecutionId is provided, filters by it directly. Otherwise, filters by releaseId, phaseIdentifier, activityIdentifier, and retryIndex \(defaults to 0 if not provided\).

Optional activity execution ID. If provided, filters by this ID directly.

Optional retry index. Used when activityExecutionId is not provided. Defaults to 0 if not specified.

Successfully retrieved activity execution details

Detailed information about an activity execution

activity\_execution\_id string Required

ID of the activity execution

end\_ts integer · int64 Optional

End timestamp in milliseconds

group\_type string · enum Optional

Whether this activity is a single execution or a loop container

Identifier of the activity

name string Required

Name of the activity

Identifier of the phase

phaseName string Required

Name of the phase

phase\_execution\_id string Required

retry\_id string Optional

Retry ID of the activity execution

retry\_index integer · int32 Optional

Retry index of the activity execution

root\_retry\_id string Optional

Root retry ID of the activity execution

start\_ts integer · int64 Optional

Start timestamp in milliseconds

Status of orchestration execution activities

YAML configuration of the activity

get/orchestration/release/\{releaseId\}/phase/\{phaseIdentifier\}/activity/\{activityIdentifier\}

```
GET /api/orchestration/release/{releaseId}/phase/{phaseIdentifier}/activity/{activityIdentifier} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "activity_execution_id": "text",
 "end_ts": 1,
 "failureInfo": {
  "code": "text",
  "msg": "text"
 },
 "group_type": "SINGLE",
 "identifier": "text",
 "name": "text",
 "phaseIdentifier": "text",
 "phaseName": "text",
 "phase_execution_id": "text",
 "pipeline": {
  "executionId": "text",
  "identifier": "text"
 },
 "process_execution_id": "text",
 "retry_id": "text",
 "retry_index": 1,
 "root_retry_id": "text",
 "start_ts": 1,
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
 "yaml": "text"
}
```
### Get Events by Entity Type and Entity IDDirect link to heading(get-orchestration-entitytype-events-entityid)

Retrieve a cursor-based paginated list of events for a specific entity type and entity ID, sorted by created\_at in descending order

entityType string · enum Required

Type of entity for events

entityId string Required

The ID of the entity

eventType string Optional

Optional filter by event type

Successful response for events

get/orchestration/\{entityType\}/events/\{entityId\}

```
GET /api/orchestration/{entityType}/events/{entityId} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "events": [
  {
   "createdAt": 1,
   "createdBy": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "entityId": "text",
   "entityType": "Task",
   "eventMetadata": {
    "from": "text",
    "to": "text"
   },
   "type": "Status"
  }
 ],
 "last": true,
 "nextRequest": {
  "cursor": "text",
  "limit": 1
 }
}
```
### Get Paginated Activities by Release IDDirect link to heading(get-release-releaseid-execution-activities)

Retrieve a paginated list of orchestration execution activities for a specific release with optional filters.

**Sortable fields:** `start_ts`, `startTs`, `end_ts`, `endTs`, `last_updated_at`, `lastUpdatedAt`, `created_at`, `createdAt`, `name`, `identifier`, `status`, `type`. Sort format: `sort=field_name&sort=direction` where direction is `asc` or `desc`. Examples: `sort=start_ts&sort=desc` or `sort=endTs&sort=asc`.

page integer Optional

size integer Optional

sort string\[\]Optional

Sort parameters as an array. Format: `[field_name, direction]` where direction is `asc` or `desc`.
Supported fields: `start_ts`, `startTs`, `end_ts`, `endTs`, `last_updated_at`, `lastUpdatedAt`, `created_at`, `createdAt`, `name`, `identifier`, `status`, `type`.
When used in query params, use format: `sort=field_name&sort=direction` \(e.g., `sort=start_ts&sort=desc`\).

Example: `{"value":["created_at","asc"]}`

phaseIdentifier string Optional

Filter activities by phase identifier

Filter activities that started on or after this timestamp \(in milliseconds\). Activities with start\_ts >= startTs will be included.

Filter activities that started on or before this timestamp \(in milliseconds\). Activities with start\_ts <= endTs will be included.

taskUserReferenceId string Optional

Filter activities that were triggered by tasks with the specified user\_reference\_id. Only activities linked to tasks via the activity\_task\_id table will be returned.

Paginated orchestration execution activities

empty boolean Required

Whether the current page is empty

first boolean Required

Whether this is the first page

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

get/release/\{releaseId\}/execution/activities

```
GET /api/release/{releaseId}/execution/activities HTTP/1.1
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
| [Previous Orchestration Activities](../../release-orchestration/api-reference/orchestration-activities.md) | [Next Conflicts](../../release-orchestration/api-reference/conflicts.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.