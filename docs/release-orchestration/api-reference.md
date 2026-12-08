---
title: "api-reference"
path: /release-orchestration/api-reference.md
depth: 1
in_degree: 1
out_degree: 1
images_b64: 0
---
### Create New Release GroupDirect link to heading(post-releasegroup)

post

Create a new Release Group.

Query parameters

orgIdentifier string Optional

Organisation Identifier

projectIdentifier string Optional

Project Identifier

Header parameters

Harness-Account string Required

Account Identifier

Body

processGitBranch string Optional

Git branch used to read the orchestration process definition for releases in this group. Required when the process is stored in Git.

processIdentifier string Optional

Identifier of the orchestration process

processInputIdentifier string Optional

Identifier of the orchestration process input

yaml string Required

Responses

200

Example response

application/json

id string Optional

yaml string Optional

400

Error Response body

403

404

500

post/releaseGroup

```
POST /api/releaseGroup HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 100

{
 "processGitBranch": "text",
 "processIdentifier": "text",
 "processInputIdentifier": "text",
 "yaml": "text"
}
```
```
{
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
 "id": "text",
 "yaml": "text"
}
```
### Fetch List of Release GroupDirect link to heading(get-releasegroup-summary)

get

searchTerm string Optional

Optional search string to filter releases by name.

status string\[\]Optional

type string · enum Optional

Optional release type filter \(Orchestration or Tracking\)

Possible values:

page integer Optional

size integer Optional

sort string\[\]Optional

Sort parameters as an array. Format: `[field_name, direction]` where direction is `asc` or `desc`.
Supported fields: `start_ts`, `startTs`, `end_ts`, `endTs`, `last_updated_at`, `lastUpdatedAt`, `created_at`, `createdAt`, `name`, `identifier`, `status`, `type`.
When used in query params, use format: `sort=field_name&sort=direction` \(e.g., `sort=start_ts&sort=desc`\).

Example: `{"value":["created_at","asc"]}`

This wraps the list of all release groups along with pagination

empty boolean Required

first boolean Required

last boolean Required

number integer Required

numberOfElements integer Required

size integer Required

totalElements integer Required

totalPages integer Required

get/releaseGroup/summary

```
GET /api/releaseGroup/summary HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "autoExecuteOnSchedule": false,
   "cadence": {
    "duration": "text",
    "endDate": "text",
    "frequency": "Daily",
    "spec": {
     "freq": "Weekly",
     "interval": 1,
     "weekdays": [
      "MO"
     ]
    },
    "startDate": "text",
    "timezone": "text"
   },
   "color": "text",
   "description": "text",
   "id": "text",
   "identifier": "text",
   "lastUpdatedAt": 1,
   "lastUpdatedBy": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "name": "text",
   "processIdentifier": "text",
   "processInputIdentifier": "text",
   "releaseType": "System",
   "releaseVersion": "text",
   "tags": {
    "ANY_ADDITIONAL_PROPERTY": "text"
   }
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
### Get Release Group by IDDirect link to heading(get-releasegroup-releasegroupid)

Retrieve details of a specific Release Group.

Path parameters

releaseGroupId string Required

The ID of the release group.

Response for Get Release Group API

autoExecuteOnSchedule boolean Optional

Automatically execute releases when their scheduled time arrives

Default: `false`

Git branch used to read the orchestration process definition for releases in this group. Empty when the process is not stored in Git.

Identifier for the orchestration process.

Identifier for the orchestration process input.

YAML representation of the release group.

get/releaseGroup/\{releaseGroupId\}

```
GET /api/releaseGroup/{releaseGroupId} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "autoExecuteOnSchedule": false,
 "processGitBranch": "text",
 "processIdentifier": "text",
 "processInputIdentifier": "text",
 "yaml": "text"
}
```
### Update Release GroupDirect link to heading(put-releasegroup-releasegroupid)

put

The ID of the release group to be updated.

Git branch used to read the orchestration process definition for releases in this group. Omit to keep the current branch.

Update release group response

put/releaseGroup/\{releaseGroupId\}

```
PUT /api/releaseGroup/{releaseGroupId} HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 100

### Delete Release Group by IDDirect link to heading(delete-releasegroup-releasegroupid)

delete

Delete a specific Release Group by its ID.

The ID of the release group to delete.

Response for Delete Release Group API

data boolean Optional

delete/releaseGroup/\{releaseGroupId\}

```
DELETE /api/releaseGroup/{releaseGroupId} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"data": true
}
```
### Partially Update Release GroupDirect link to heading(patch-releasegroup-releasegroupid)

patch

Partially update a release group without recreating releases. Currently supports updating autoExecuteOnSchedule field.

Patch release group response

id string Required

patch/releaseGroup/\{releaseGroupId\}

```
PATCH /api/releaseGroup/{releaseGroupId} HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 31

{
"autoExecuteOnSchedule": false
}
```
```
{
"autoExecuteOnSchedule": true,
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
"id": "text"
}
```
### Get Component Details for a given releaseGroupIdDirect link to heading(get-releasegroup-releasegroupid-components)

This wraps the components that are tied to a release

401

get/releaseGroup/\{releaseGroupId\}/components

```
GET /api/releaseGroup/{releaseGroupId}/components HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"components": [
{
"environments": {
"filterType": "Equals",
"refs": [
"text"
]
},
"orgIdentifier": "text",
"pipelines": {
"filterType": "Equals",
"refs": [
"text"
]
},
"projectIdentifier": "text",
"services": {
"filterType": "Equals",
"refs": [
"text"
]
}
}
]
}
```
### Fetch Release ConflictsDirect link to heading(get-releasegroup-releasegroupid-conflicts)

Fetch a paginated list of release conflicts for a release group with optional status filtering

ID of the release group

conflictStatus string\[\]Optional

get/releaseGroup/\{releaseGroupId\}/conflicts

```
GET /api/releaseGroup/{releaseGroupId}/conflicts HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"content": [
{
"comment": "text",
"conflictResolvedAt": 1,
"conflictResolvedBy": {
"email": "text",
"identifier": "text"
},
"createdAt": 1,
"endTs": 1,
"executionStatus": "ABORTED",
"lastUpdatedAt": 1,
"orgIdentifier": "text",
"pipelineIdentifier": "text",
"pipelineName": "text",
"planExecutionId": "text",
"projectIdentifier": "text",
"releaseInfoList": [
{
"recommended": true,
"releaseGroupId": "text",
"releaseId": "text",
"releaseName": "text",
"version": "text"
}
],
"runSequenceId": 1,
"startTs": 1,
"status": "Conflict",
"triggerType": "MANUAL",
"triggeredBy": {
"avatar": "text",
"email": "text",
"id": "text",
"name": "text",
"triggerType": "MANUAL"
},
"type": "System"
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
[Next Releases](../release-orchestration/api-reference/releases.md)

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.