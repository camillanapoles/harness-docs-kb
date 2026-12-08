---
title: "orchestration-process-blueprints"
path: /release-orchestration/api-reference/orchestration-process-blueprints.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Create Process BlueprintDirect link to heading(post-orchestration-process-blueprint)

post

Create a process blueprint identity with its first version

Query parameters

orgIdentifier string Optional

Organisation Identifier

projectIdentifier string Optional

Project Identifier

Header parameters

Harness-Account string Required

Account Identifier

Body

yaml string · min: 1 Required

Process template YAML \(root processBlueprint\)

Responses

200

Process template created

application/json

createdAt integer · int64 Optional

description string Optional

identifier string · min: 1 Required

Process template identifier

lastUpdatedAt integer · int64 Optional

name string · min: 1 Required

Display name from the selected version YAML

version string · min: 1 Required

Version label for this row

Immutable process blueprint YAML for this version

400

Error Response body

403

409

500

post/orchestration/process-blueprint

```
POST /api/orchestration/process-blueprint HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 15

{
 "yaml": "text"
}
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
 "identifier": "text",
 "lastUpdatedAt": 1,
 "lastUpdatedBy": {
  "email": "text",
  "identifier": "text",
  "name": "text"
 },
 "name": "text",
 "version": "text",
 "yaml": "text"
}
```
### List Process BlueprintsDirect link to heading(get-orchestration-process-blueprint-summary)

get

List process blueprint versions in scope \(one row per identifier \+ version\)

searchTerm string Optional

Optional search string to filter releases by name.

page integer Optional

size integer Optional

sort string\[\]Optional

Sort parameters as an array. Format: `[field_name, direction]` where direction is `asc` or `desc`.
Supported fields: `start_ts`, `startTs`, `end_ts`, `endTs`, `last_updated_at`, `lastUpdatedAt`, `created_at`, `createdAt`, `name`, `identifier`, `status`, `type`.
When used in query params, use format: `sort=field_name&sort=direction` \(e.g., `sort=start_ts&sort=desc`\).

Example: `{"value":["created_at","asc"]}`

Paginated process blueprint summary

last boolean Required

number integer Required

size integer Required

totalElements integer Required

totalPages integer Required

get/orchestration/process-blueprint/summary

```
GET /api/orchestration/process-blueprint/summary HTTP/1.1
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
   "identifier": "text",
   "lastUpdatedAt": 1,
   "lastUpdatedBy": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "name": "text",
   "version": "text"
  }
 ],
 "last": true,
 "number": 1,
 "size": 1,
 "totalElements": 1,
 "totalPages": 1
}
```
### Get Process BlueprintDirect link to heading(get-orchestration-process-blueprint-identifier)

Get a specific process blueprint version

Path parameters

Version label to fetch

Process template version

404

get/orchestration/process-blueprint/\{identifier\}

```
GET /api/orchestration/process-blueprint/{identifier}?version=text HTTP/1.1
Harness-Account: text
Accept: */*
```
### List Process Blueprint VersionsDirect link to heading(get-orchestration-process-blueprint-identifier-versions)

List all immutable versions for a process blueprint identity

Process template versions

get/orchestration/process-blueprint/\{identifier\}/versions

```
GET /api/orchestration/process-blueprint/{identifier}/versions HTTP/1.1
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
   "identifier": "text",
   "lastUpdatedAt": 1,
   "lastUpdatedBy": {
    "email": "text",
    "identifier": "text",
    "name": "text"
   },
   "name": "text",
   "version": "text",
   "yaml": "text"
  }
 ]
}
```
### Add Process Blueprint VersionDirect link to heading(post-orchestration-process-blueprint-identifier-versions)

Add a new immutable version. Existing versions cannot be updated.

Process template YAML; processBlueprint.id must match path identifier

Version created

post/orchestration/process-blueprint/\{identifier\}/versions

```
POST /api/orchestration/process-blueprint/{identifier}/versions HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 15

### Delete Process Blueprint VersionDirect link to heading(delete-orchestration-process-blueprint-identifier-versions-version)

delete

Delete a process blueprint version

204

Version deleted

```
No content
```
delete/orchestration/process-blueprint/\{identifier\}/versions/\{version\}

```
DELETE /api/orchestration/process-blueprint/{identifier}/versions/{version} HTTP/1.1
Harness-Account: text
Accept: */*
```
| [Previous Process Executions](../../release-orchestration/api-reference/process-executions.md) | [Next Promotion](../../release-orchestration/api-reference/promotion.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.