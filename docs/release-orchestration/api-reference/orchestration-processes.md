---
title: "orchestration-processes"
path: /release-orchestration/api-reference/orchestration-processes.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Create Orchestration ProcessDirect link to heading(post-orchestration-process)

post

Create a new orchestration process

Query parameters

orgIdentifier string Optional

Organisation Identifier

projectIdentifier string Optional

Project Identifier

Header parameters

Harness-Account string Required

Account Identifier

Body

yaml string Required

YAML configuration for the orchestration process

Responses

200

Response for successful orchestration process creation

application/json

identifier string Required

Identifier of the created process

YAML configuration of the process

400

Error Response body

403

500

post/orchestration/process

```
POST /api/orchestration/process HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 200

{
 "git_details": {
  "base_branch": "text",
  "branch": "text",
  "commit_msg": "text",
  "connector_ref": "text",
  "file_url": "text",
  "is_new_branch": true,
  "path": "text",
  "repo": "text",
  "store_type": "INLINE"
 },
 "yaml": "text"
}
```
```
{
 "git_details": {
  "base_branch": "text",
  "branch": "text",
  "commit_msg": "text",
  "connector_ref": "text",
  "file_url": "text",
  "is_new_branch": true,
  "path": "text",
  "repo": "text",
  "store_type": "INLINE"
 },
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
### Fetch List of Orchestration ProcessesDirect link to heading(get-orchestration-process-summary)

get

searchTerm string Optional

Optional search string to filter releases by name.

page integer Optional

size integer Optional

sort string\[\]Optional

Sort parameters as an array. Format: `[field_name, direction]` where direction is `asc` or `desc`.
Supported fields: `start_ts`, `startTs`, `end_ts`, `endTs`, `last_updated_at`, `lastUpdatedAt`, `created_at`, `createdAt`, `name`, `identifier`, `status`, `type`.
When used in query params, use format: `sort=field_name&sort=direction` \(e.g., `sort=start_ts&sort=desc`\).

Example: `{"value":["created_at","asc"]}`

processIdentifiers string\[\]Optional

Optional list of process identifiers to filter by. Supports scope prefixes: "account.", "org.", or plain "" \(project scope\).

This wraps the list of all orchestration processes along with pagination

empty boolean Required

first boolean Required

last boolean Required

number integer Required

numberOfElements integer Required

size integer Required

totalElements integer Required

totalPages integer Required

404

get/orchestration/process/summary

```
GET /api/orchestration/process/summary HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "attachedReleaseGroupCount": 1,
   "createdAt": 1,
   "createdBy": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "description": "text",
   "git_details": {
    "base_branch": "text",
    "branch": "text",
    "commit_msg": "text",
    "connector_ref": "text",
    "file_url": "text",
    "is_new_branch": true,
    "path": "text",
    "repo": "text",
    "store_type": "INLINE"
   },
   "identifier": "text",
   "lastUpdatedAt": 1,
   "lastUpdatedBy": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "name": "text"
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
### Get Orchestration ProcessDirect link to heading(get-orchestration-process-identifier)

Get orchestration process by identifier

Path parameters

Identifier of the orchestration process

git\_branch string Optional

Optional git branch to fetch the process YAML from \(for remote/git-backed processes\)

Response for Get Orchestration Process API

YAML representation of the orchestration process

get/orchestration/process/\{identifier\}

```
GET /api/orchestration/process/{identifier} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "cache_response": {
  "cache_state": "VALID_CACHE",
  "is_sync_enabled": true,
  "last_updated_at": 1,
  "ttl_left": 1
 },
 "git_details": {
  "base_branch": "text",
  "branch": "text",
  "commit_msg": "text",
  "connector_ref": "text",
  "file_url": "text",
  "is_new_branch": true,
  "path": "text",
  "repo": "text",
  "store_type": "INLINE"
 },
 "identifier": "text",
 "yaml": "text"
}
```
### Update Orchestration ProcessDirect link to heading(put-orchestration-process-identifier)

put

Update an orchestration process with the provided YAML configuration

The identifier of the orchestration process to update

Response for successful orchestration process update

Identifier of the updated orchestration process

YAML configuration of the updated orchestration process

put/orchestration/process/\{identifier\}

```
PUT /api/orchestration/process/{identifier} HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 200

### Delete Orchestration ProcessDirect link to heading(delete-orchestration-process-identifier)

delete

Delete an orchestration process by identifier

The identifier of the orchestration process to delete

204

Orchestration process deleted successfully

```
No content
```
delete/orchestration/process/\{identifier\}

```
DELETE /api/orchestration/process/{identifier} HTTP/1.1
Harness-Account: text
Accept: */*
```
### Fetch List of Attached Release Groups for Orchestration ProcessDirect link to heading(post-orchestration-process-identifier-attachedreleasegroups)

Retrieve a paginated list of release groups attached to orchestration processes with optional filtering

The identifier of the orchestration process

filterOrgIdentifier string Optional

Optional organization identifier to filter processes

filterProjectIdentifier string Optional

Optional project identifier to filter processes

Paginated list of release groups attached to orchestration processes

post/orchestration/process/\{identifier\}/attachedReleaseGroups

```
POST /api/orchestration/process/{identifier}/attachedReleaseGroups HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 63

{
"filterOrgIdentifier": "text",
"filterProjectIdentifier": "text"
}
```
```
{
"content": [
{
"accountIdentifier": "text",
"id": "text",
"identifier": "text",
"name": "text",
"orgIdentifier": "text",
"projectIdentifier": "text"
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
### Execute Orchestration ProcessDirect link to heading(post-orchestration-process-identifier-execute)

Execute an orchestration process without creating a release \(on-the-go execution\)

The identifier of the orchestration process to execute

Optional branch to fetch remote process/activity YAMLs from. If omitted, the default branch is used.

inputIdentifier string Required

Process input identifier to use for this execution \(required\)

inputYaml string Required

Input YAML to configure global and phase inputs for this execution

Execution started successfully

Response for starting a release or process execution

executionId string Optional

Navigation slug for the started process execution \(on-the-go process execute only\)

Identifier of the started release or orchestration process

YAML content of the release or execution input

post/orchestration/process/\{identifier\}/execute

```
POST /api/orchestration/process/{identifier}/execute HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 64

{
"gitBranch": "text",
"inputIdentifier": "text",
"inputYaml": "text"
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
### Get Process Execution HistoryDirect link to heading(get-orchestration-process-identifier-executions)

Get list of all executions \(on-the-go runs\) for a specific process

executionType string · enum Optional

Filter by execution type \(PROCESS for on-the-go executions, RELEASE for release-based executions\). If not provided, returns all executions.

Possible values:

startTs integer · int64 Optional

Filter executions created on or after this timestamp \(milliseconds\)

endTs integer · int64 Optional

Filter executions created on or before this timestamp \(milliseconds\)

Filter executions by the git branch they were triggered on \(remote processes only\)

Process execution history retrieved successfully

get/orchestration/process/\{identifier\}/executions

```
GET /api/orchestration/process/{identifier}/executions HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"content": {
"content": [
{
"createdAt": 1,
"endedAt": 1,
"executionId": "text",
"executionType": "RELEASE",
"processIdentifier": "text",
"processInputIdentifier": "text",
"processName": "text",
"releaseInfo": {
"identifier": "text",
"version": "text"
},
"startedAt": 1,
"status": "Running",
"triggeredBy": {
"avatar": "text",
"email": "text",
"id": "text",
"name": "text",
"triggerType": "MANUAL"
},
"updatedAt": 1
}
],
"last": true,
"number": 1,
"size": 1,
"totalElements": 1,
"totalPages": 1
}
}
```
### Get Expanded Orchestration Process YAMLDirect link to heading(get-orchestration-process-identifier-expanded)

Resolve process.blueprint \(if present\), merge blueprint phases/activities with inserts, and return the executable Process YAML. Does not persist the expansion. Each activity includes origin: blueprint \(from the Process Blueprint\) or process \(inserted by the Process author\) so the UI can distinguish ownership. Returns 400 if the process does not reference a blueprint.

Optional git branch for remote/git-backed processes

Response for expanded \(blueprint-merged\) Process YAML. Activities in the YAML include origin \(blueprint \| process\) for UI ownership.

Executable Process YAML after expanding process.blueprint inserts

get/orchestration/process/\{identifier\}/expanded

```
GET /api/orchestration/process/{identifier}/expanded HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"identifier": "text",
"yaml": "text"
}
```
### Create Orchestration Process InputDirect link to heading(post-orchestration-process-identifier-input)

Create a new orchestration process input with the provided YAML configuration

YAML configuration for the orchestration process input

Response for successful orchestration process input creation

YAML configuration of the process input

post/orchestration/process/\{identifier\}/input

```
POST /api/orchestration/process/{identifier}/input HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 200

```
{
 "git_details": {
  "base_branch": "text",
  "branch": "text",
  "commit_msg": "text",
  "connector_ref": "text",
  "file_url": "text",
  "is_new_branch": true,
  "path": "text",
  "repo": "text",
  "store_type": "INLINE"
 },
 "identifier": "text",
 "yaml": "text"
}
```
### Get Orchestration Process MetadataDirect link to heading(get-orchestration-process-identifier-metadata)

Retrieve metadata for an orchestration process without its YAML content

Metadata for a single orchestration process \(no YAML\)

attachedReleaseGroupCount integer Required

createdAt integer · int64 Required

description string Optional

lastUpdatedAt integer · int64 Required

name string Required

get/orchestration/process/\{identifier\}/metadata

```
GET /api/orchestration/process/{identifier}/metadata HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "attachedReleaseGroupCount": 1,
 "createdAt": 1,
 "createdBy": {
  "email": "text",
  "identifier": "text",
  "name": "text"
 },
 "description": "text",
 "git_details": {
  "base_branch": "text",
  "branch": "text",
  "commit_msg": "text",
  "connector_ref": "text",
  "file_url": "text",
  "is_new_branch": true,
  "path": "text",
  "repo": "text",
  "store_type": "INLINE"
 },
 "identifier": "text",
 "lastUpdatedAt": 1,
 "lastUpdatedBy": {
  "email": "text",
  "identifier": "text",
  "name": "text"
 },
 "name": "text"
}
```
### Move Orchestration Process to GitDirect link to heading(post-orchestration-process-identifier-move-config)

Move an inline orchestration process to a remote git repository. Processes already stored remotely cannot be moved. Existing process inputs are left unchanged \(may remain INLINE\).

The identifier of the orchestration process to move

502

post/orchestration/process/\{identifier\}/move-config

```
POST /api/orchestration/process/{identifier}/move-config HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 186

{
 "git_details": {
  "base_branch": "text",
  "branch": "text",
  "commit_msg": "text",
  "connector_ref": "text",
  "file_url": "text",
  "is_new_branch": true,
  "path": "text",
  "repo": "text",
  "store_type": "INLINE"
 }
}
```
### Fetch List of Orchestration Process InputsDirect link to heading(get-orchestration-process-processidentifier-input-summary)

Retrieve a paginated list of orchestration process inputs for a specific process

processIdentifier string Required

Paginated list of orchestration process inputs

get/orchestration/process/\{processIdentifier\}/input/summary

```
GET /api/orchestration/process/{processIdentifier}/input/summary HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "createdAt": 1,
   "createdBy": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "description": "text",
   "git_details": {
    "base_branch": "text",
    "branch": "text",
    "commit_msg": "text",
    "connector_ref": "text",
    "file_url": "text",
    "is_new_branch": true,
    "path": "text",
    "repo": "text",
    "store_type": "INLINE"
   },
   "identifier": "text",
   "lastUpdatedAt": 1,
   "lastUpdatedBy": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "name": "text",
   "status": "Incomplete"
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
### Get Orchestration Process InputDirect link to heading(get-orchestration-process-processidentifier-input-identifier)

Get an orchestration process input by process identifier and input identifier

The identifier of the orchestration process input

Optional git branch to fetch the process input YAML from \(for remote/git-backed process inputs\)

Response for successful orchestration process input retrieval

Identifier of the orchestration process input

YAML configuration of the orchestration process input

get/orchestration/process/\{processIdentifier\}/input/\{identifier\}

```
GET /api/orchestration/process/{processIdentifier}/input/{identifier} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "cache_response": {
  "cache_state": "VALID_CACHE",
  "is_sync_enabled": true,
  "last_updated_at": 1,
  "ttl_left": 1
 },
 "git_details": {
  "base_branch": "text",
  "branch": "text",
  "commit_msg": "text",
  "connector_ref": "text",
  "file_url": "text",
  "is_new_branch": true,
  "path": "text",
  "repo": "text",
  "store_type": "INLINE"
 },
 "identifier": "text",
 "processIdentifier": "text",
 "yaml": "text"
}
```
### Update Orchestration Process InputDirect link to heading(put-orchestration-process-processidentifier-input-identifier)

Update an orchestration process input with the provided YAML configuration

The identifier of the orchestration process input to update

Response for successful orchestration process input update

Identifier of the updated orchestration process input

YAML configuration of the updated orchestration process input

put/orchestration/process/\{processIdentifier\}/input/\{identifier\}

```
PUT /api/orchestration/process/{processIdentifier}/input/{identifier} HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 200

```
{
"git_details": {
"base_branch": "text",
"branch": "text",
"commit_msg": "text",
"connector_ref": "text",
"file_url": "text",
"is_new_branch": true,
"path": "text",
"repo": "text",
"store_type": "INLINE"
},
"identifier": "text",
"processIdentifier": "text",
"yaml": "text"
}
```
### Delete Orchestration Process InputDirect link to heading(delete-orchestration-process-processidentifier-input-identifier)

Delete an orchestration process input by process identifier and input identifier

The identifier of the orchestration process input to delete

Orchestration process input deleted successfully

delete/orchestration/process/\{processIdentifier\}/input/\{identifier\}

```
DELETE /api/orchestration/process/{processIdentifier}/input/{identifier} HTTP/1.1
Harness-Account: text
Accept: */*
```
### Move Orchestration Process Input to GitDirect link to heading(post-orchestration-process-processidentifier-input-identifier-move-config)

Move an inline process input to a remote git repository. Parent process must be remote. Input already stored remotely cannot be moved. Git repository and connector must match the parent process. Branch is required but is not validated against a process-pinned branch \(processes do not persist a branch; Save-to-Git may commit to a new branch\).

post/orchestration/process/\{processIdentifier\}/input/\{identifier\}/move-config

```
POST /api/orchestration/process/{processIdentifier}/input/{identifier}/move-config HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 186

### Validate Orchestration Process InputDirect link to heading(post-orchestration-process-processidentifier-input-identifier-validate)

On-demand cross-entity validation for a process input. Checks that all activity `with` keys are recognised \(X4 warning\) and that all required activity inputs are covered \(X5 error\). Returns HTTP 200 with a validation report regardless of outcome — never modifies any state.

Result of an on-demand process input cross-entity validation

Result of an on-demand process input cross-entity validation \(X4/X5\)

errors string\[\]Required

Blocking validation errors \(e.g. required activity inputs not covered by with values\)

warnings string\[\]Required

Non-blocking validation warnings \(e.g. with keys not present in activity inputs definitions\)

post/orchestration/process/\{processIdentifier\}/input/\{identifier\}/validate

```
POST /api/orchestration/process/{processIdentifier}/input/{identifier}/validate HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "errors": [
  "text"
 ],
 "warnings": [
  "text"
 ]
}
```
### Get Orchestration Process Input MetadataDirect link to heading(get-orchestration-process-processidentifier-input-inputidentifier-metadata)

Retrieve metadata for an orchestration process input without its YAML content

Metadata for a single orchestration process input \(no YAML\)

status string · enum Required Possible values:

get/orchestration/process/\{processIdentifier\}/input/\{inputIdentifier\}/metadata

```
GET /api/orchestration/process/{processIdentifier}/input/{inputIdentifier}/metadata HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "createdAt": 1,
 "createdBy": {
  "email": "text",
  "identifier": "text",
  "name": "text"
 },
 "description": "text",
 "git_details": {
  "base_branch": "text",
  "branch": "text",
  "commit_msg": "text",
  "connector_ref": "text",
  "file_url": "text",
  "is_new_branch": true,
  "path": "text",
  "repo": "text",
  "store_type": "INLINE"
 },
 "identifier": "text",
 "lastUpdatedAt": 1,
 "lastUpdatedBy": {
  "email": "text",
  "identifier": "text",
  "name": "text"
 },
 "name": "text",
 "status": "Incomplete"
}
```
| [Previous Releases](../../release-orchestration/api-reference/releases.md) | [Next Orchestration Activities](../../release-orchestration/api-reference/orchestration-activities.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.