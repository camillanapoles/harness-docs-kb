---
title: "registry-v3-lifecycle"
path: /artifact-registry/api-reference/registry-v3-lifecycle.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### List lifecycle executionsDirect link to heading(get-v3-lifecycle-executions)

get

Lists lifecycle executions for the given scope, optionally filtered by policy.

Query parameters

account\_identifier string Required

Unique identifier for the Harness account.

org\_identifier string Optional

Unique identifier for the organization within the account.

Example: `default` or `engineering_org`

project\_identifier string Optional

Unique identifier for the project within the organization.

Example: `my_project` or `frontend_services`

page integer · int64 Optional

The page number for pagination \(0-indexed\).

Used to navigate through large result sets. Combined with `size` parameter
to control which subset of results to return.

Example: `page=0` returns the first page, `page=1` returns the second page

Default: `0`

size integer · int64 · min: 1 · max: 100 Optional

The number of items to return per page.

Controls the page size for paginated results.

Example: `size=50` returns up to 50 items per page

Default: `20`

search\_term string Optional

Search term for filtering results.

Example: `search_term=prod` might match keys like "production", "prod-env", etc.

scope string · enum Optional

**Scope of lifecycle rules/executions to list**
- **none** – current space only \(default\)
- **ancestors** – current space **plus** all parent spaces
- **descendants** – current space **plus** all child spaces

If omitted, `none` is assumed.

Possible values:

package\_types string\[\]Optional

Registry Package Type

registry\_ids string · uuid\[\]Optional

Unique id for the registry.
Note: This parameter should have one id if package query param is provided

Example: `["12345678-1234-1234-1234-123456789012","aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"]`

status string · enum Optional

Filter executions by status.

Responses

200

Response for list lifecycle executions

application/json

hasMore boolean Required

page integer · int64 Required

size integer · int64 Required

default

Error response.

get/v3/lifecycle/executions

```
GET /api/v3/lifecycle/executions?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "hasMore": true,
 "items": [
  {
   "completedAt": 1,
   "createdAt": 1,
   "id": "text",
   "message": "text",
   "orgIdentifier": "text",
   "packagesAffected": 1,
   "policyId": "text",
   "policyName": "text",
   "projectIdentifier": "text",
   "protected": 1,
   "registriesAffected": 1,
   "startedAt": 1,
   "status": "PENDING",
   "storageReclaimed": "text",
   "triggerType": "SCHEDULED",
   "versionsDeleted": 1
  }
 ],
 "page": 1,
 "size": 1
}
```
### Trigger a dry-run lifecycle executionDirect link to heading(post-v3-lifecycle-executions)

post

Triggers a dry-run execution for a lifecycle rule.

Body

policyId string Required

201

Lifecycle dry-run execution created successfully

completedAt integer · int64 Optional

createdAt integer · int64 Required

id string Required

message string Optional

packagesAffected integer · int64 Required

policyName string Required

Name of the lifecycle policy that triggered this execution.

protected integer · int64 Required

registriesAffected integer · int64 Required

startedAt integer · int64 Optional

status string · enum Required Possible values:

storageReclaimed string Required

triggerType string · enum Required Possible values:

versionsDeleted integer · int64 Required

post/v3/lifecycle/executions

```
POST /api/v3/lifecycle/executions?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 19

{
 "policyId": "text"
}
```
```
{
 "completedAt": 1,
 "createdAt": 1,
 "id": "text",
 "message": "text",
 "orgIdentifier": "text",
 "packagesAffected": 1,
 "policyId": "text",
 "policyName": "text",
 "projectIdentifier": "text",
 "protected": 1,
 "registriesAffected": 1,
 "startedAt": 1,
 "status": "PENDING",
 "storageReclaimed": "text",
 "triggerType": "SCHEDULED",
 "versionsDeleted": 1
}
```
### Get a lifecycle executionDirect link to heading(get-v3-lifecycle-executions-executionid)

Returns a specific lifecycle execution by ID.

Path parameters

executionId string Required

The lifecycle execution ID.

Lifecycle execution response

get/v3/lifecycle/executions/\{executionId\}

```
GET /api/v3/lifecycle/executions/{executionId}?account_identifier=text HTTP/1.1
Accept: */*
```
### List lifecycle execution itemsDirect link to heading(get-v3-lifecycle-executions-executionid-items)

Lists the artifact-level items evaluated during a lifecycle execution.

Filter items by outcome status.

Execution items list.

get/v3/lifecycle/executions/\{executionId\}/items

```
GET /api/v3/lifecycle/executions/{executionId}/items?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "hasMore": true,
 "items": [
  {
   "lastDownloadedAt": 1,
   "orgIdentifier": "text",
   "packageName": "text",
   "packageType": "DOCKER",
   "projectIdentifier": "text",
   "reason": "text",
   "registryName": "text",
   "size": "text",
   "status": "PROTECTED",
   "version": "text",
   "versionCreatedAt": 1,
   "versionId": "text"
  }
 ],
 "page": 1,
 "size": 1
}
```
### List lifecycle rulesDirect link to heading(get-v3-lifecycle-rules)

Lists lifecycle rules for the given scope.

sort string Optional

The sort for the results.
Accepted pattern: `sort_field:sort_order` where sort\_field is the field name
and sort\_order is either `asc` or `desc`.

Examples: `name:asc`, `modifiedAt:desc`

action string · enum Optional

Lifecycle action

Response for list lifecycle rules

get/v3/lifecycle/rules

```
GET /api/v3/lifecycle/rules?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "hasMore": true,
 "items": [
  {
   "action": "DELETE",
   "applyTo": {
    "mode": "EXPLICIT",
    "registries": [
     "text"
    ]
   },
   "createdAt": 1,
   "createdBy": {
    "display_name": "text",
    "email": "text",
    "type": "text",
    "uid": "text"
   },
   "criteria": {
    "match": "ALL",
    "rules": [
     {
      "config": {
       "unit": "DAYS",
       "value": 1
      },
      "type": "KEEP_LAST_N"
     }
    ]
   },
   "description": "text",
   "enabled": true,
   "filterConfig": {
    "packageNameAllowedPattern": [
     "text"
    ],
    "packageType": "DOCKER",
    "tagNameAllowedPattern": [
     "text"
    ]
   },
   "hasLocalAssignment": true,
   "id": "text",
   "lastRunAt": 1,
   "name": "text",
   "nextRunAt": 1,
   "orgIdentifier": "text",
   "packageType": "text",
   "projectIdentifier": "text",
   "schedule": {
    "expression": "text",
    "timezone": "text"
   },
   "updatedAt": 1,
   "updatedBy": {
    "display_name": "text",
    "email": "text",
    "type": "text",
    "uid": "text"
   }
  }
 ],
 "page": 1,
 "size": 1
}
```
### Create a lifecycle ruleDirect link to heading(post-v3-lifecycle-rules)

Creates a new lifecycle rule.

action string · enum Required Possible values:

description string Optional

filterConfig one of Optional

Filter configuration for a lifecycle rule, discriminated by packageType. Set packageType to select the correct variant: DOCKER, MAVEN, HUGGINGFACE, or any other supported type \(generic variant\).

or

name string Required

packageType string Optional

Lifecycle rule created successfully

createdAt integer · int64 Optional

enabled boolean Required

Whether the lifecycle rule is currently enabled.

hasLocalAssignment boolean Required

Whether the lifecycle rule has at least one assignment with parent\_id matching the filter's ParentID.

lastRunAt integer · int64 Optional

Epoch milliseconds of the last execution, if any.

nextRunAt integer · int64 Optional

Epoch milliseconds of the next scheduled execution, if any.

updatedAt integer · int64 Optional

post/v3/lifecycle/rules

```
POST /api/v3/lifecycle/rules?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 383

{
 "action": "DELETE",
 "applyTo": {
  "mode": "EXPLICIT",
  "registries": [
   "text"
  ]
 },
 "criteria": {
  "match": "ALL",
  "rules": [
   {
    "config": {
     "unit": "DAYS",
     "value": 1
    },
    "type": "KEEP_LAST_N"
   }
  ]
 },
 "description": "text",
 "filterConfig": {
  "packageNameAllowedPattern": [
   "text"
  ],
  "packageType": "DOCKER",
  "tagNameAllowedPattern": [
   "text"
  ]
 },
 "name": "text",
 "packageType": "text",
 "schedule": {
  "expression": "text",
  "timezone": "text"
 }
}
```
```
{
 "action": "DELETE",
 "applyTo": {
  "mode": "EXPLICIT",
  "registries": [
   "text"
  ]
 },
 "createdAt": 1,
 "createdBy": {
  "display_name": "text",
  "email": "text",
  "type": "text",
  "uid": "text"
 },
 "criteria": {
  "match": "ALL",
  "rules": [
   {
    "config": {
     "unit": "DAYS",
     "value": 1
    },
    "type": "KEEP_LAST_N"
   }
  ]
 },
 "description": "text",
 "enabled": true,
 "filterConfig": {
  "packageNameAllowedPattern": [
   "text"
  ],
  "packageType": "DOCKER",
  "tagNameAllowedPattern": [
   "text"
  ]
 },
 "hasLocalAssignment": true,
 "id": "text",
 "lastRunAt": 1,
 "name": "text",
 "nextRunAt": 1,
 "orgIdentifier": "text",
 "packageType": "text",
 "projectIdentifier": "text",
 "schedule": {
  "expression": "text",
  "timezone": "text"
 },
 "updatedAt": 1,
 "updatedBy": {
  "display_name": "text",
  "email": "text",
  "type": "text",
  "uid": "text"
 }
}
```
### Get a lifecycle ruleDirect link to heading(get-v3-lifecycle-rules-id)

Returns a specific lifecycle rule by ID.

Lifecycle rule response

get/v3/lifecycle/rules/\{id\}

```
GET /api/v3/lifecycle/rules/{id}?account_identifier=text HTTP/1.1
Accept: */*
```
### Update a lifecycle ruleDirect link to heading(put-v3-lifecycle-rules-id)

put

Updates an existing lifecycle rule.

Lifecycle rule updated successfully

put/v3/lifecycle/rules/\{id\}

```
PUT /api/v3/lifecycle/rules/{id}?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 383

### Delete a lifecycle ruleDirect link to heading(delete-v3-lifecycle-rules-id)

delete

Deletes a lifecycle rule. Only the owner scope may delete.

204

Lifecycle rule deleted successfully.

```
No content
```
delete/v3/lifecycle/rules/\{id\}

```
DELETE /api/v3/lifecycle/rules/{id}?account_identifier=text HTTP/1.1
Accept: */*
```
### Partially update a lifecycle ruleDirect link to heading(patch-v3-lifecycle-rules-id)

patch

Partially updates a lifecycle rule. Only provided fields are modified.

Partial update body for a lifecycle rule. Only provided fields are updated.

action string · enum Optional Possible values:

enabled boolean Optional

Enable or disable the lifecycle rule.

name string Optional

patch/v3/lifecycle/rules/\{id\}

```
PATCH /api/v3/lifecycle/rules/{id}?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 398

{
"action": "DELETE",
"applyTo": {
"mode": "EXPLICIT",
"registries": [
"text"
]
},
"criteria": {
"match": "ALL",
"rules": [
{
"config": {
"unit": "DAYS",
"value": 1
},
"type": "KEEP_LAST_N"
}
]
},
"description": "text",
"enabled": true,
"filterConfig": {
"packageNameAllowedPattern": [
"text"
],
"packageType": "DOCKER",
"tagNameAllowedPattern": [
"text"
]
},
"name": "text",
"packageType": "text",
"schedule": {
"expression": "text",
"timezone": "text"
}
}
```
### Get lifecycle statsDirect link to heading(get-v3-lifecycle-stats)

Returns aggregate lifecycle execution metrics for the given scope.

Lifecycle stats.

Aggregate lifecycle execution metrics for the requested scope.

artifactsCleaned integer · int64 Required

Total artifact versions deleted across all executions.

executionsLast30Days integer · int64 Required

Number of executions that ran in the last 30 days.

Total storage reclaimed \(bytes\) across all executions.

get/v3/lifecycle/stats

```
GET /api/v3/lifecycle/stats?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
"artifactsCleaned": 1,
"executionsLast30Days": 1,
"storageReclaimed": "text"
}
```
| [Previous Registry V3 System](../../artifact-registry/api-reference/registry-v3-system.md) | [Next Registry V3 Tree View](../../artifact-registry/api-reference/registry-v3-tree-view.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

V3 lifecycle rule endpoints