---
title: "spaces"
path: /artifact-registry/api-reference/spaces.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Get artifact statsDirect link to heading(get-v1-spaces-spaceref-artifact-stats)

get

Get artifact stats

Path parameters

space\_ref string Required

Reference to the scope in which the registry exists.

Format depends on the scope:
- **Account-level**: `account_id/+`
- **Organization-level**: `account_id/org/+`
- **Project-level**: `account_id/org/project/+`

The `/+` suffix is used internally to route scoped requests.
It must be included **exactly as shown** in the URL.

Example: `{"description":"Only account ID, scoped at account level","summary":"Account-level registry","value":"acc123/+"}`

Query parameters

from string Optional

Date. Format - MM/DD/YYYY

to string Optional

Responses

200

response to get artifact stats response

application/json

status string · enum Required

Request processing status indicator

Possible values:

400

The request was invalid or malformed

401

Authentication failed or missing credentials

403

Access denied due to insufficient permissions

404

The requested resource was not found

500

An unexpected server error occurred

get/v1/spaces/\{space\_ref\}/artifact/stats

```
GET /api/v1/spaces/{space_ref}/artifact/stats HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "downloadCount": 1,
  "downloadSize": 1,
  "totalStorageSize": 1,
  "uploadSize": 1
 },
 "status": "SUCCESS"
}
```
### List artifactsDirect link to heading(get-v1-spaces-spaceref-artifacts)

Lists all the artifacts

reg\_identifier string\[\]Optional

Registry Identifier

page integer · int64 Optional

Current page number

Default: `1`

size integer · int64 Optional

Number of items per page

Default: `20`

sort\_order string Optional

sortOrder

sort\_field string Optional

sortField

search\_term string Optional

search Term.

latest\_version boolean Optional

Latest Version Filter.

deployed\_artifact boolean Optional

Deployed Artifact Filter.

package\_type string\[\]Optional

Registry Package Type

response for list artifact

get/v1/spaces/\{space\_ref\}/artifacts

```
GET /api/v1/spaces/{space_ref}/artifacts HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "artifacts": [
   {
    "artifactKey": {
     "ANY_ADDITIONAL_PROPERTY": "text"
    },
    "artifactType": "model",
    "deletedAt": "text",
    "deploymentMetadata": {
     "nonProdEnvCount": 1,
     "prodEnvCount": 1
    },
    "digestCount": 1,
    "downloadsCount": 1,
    "fileCount": 1,
    "firewallMode": "ENABLED",
    "isQuarantined": true,
    "labels": [
     "text"
    ],
    "lastModified": "text",
    "lastScannedAt": "text",
    "latestVersion": "text",
    "metadata": {
     "ANY_ADDITIONAL_PROPERTY": "anything"
    },
    "name": "text",
    "packageType": "DOCKER",
    "pullCommand": "text",
    "purl": "text",
    "quarantineReason": "text",
    "registryIdentifier": "text",
    "registryPath": "text",
    "registryType": "VIRTUAL",
    "registryUUID": "text",
    "scanId": "text",
    "scanStatus": "WARN",
    "uuid": "text",
    "version": "text"
   }
  ],
  "itemCount": 1,
  "pageCount": 100,
  "pageIndex": 0,
  "pageSize": 1
 },
 "status": "SUCCESS"
}
```
### Get storage details for given spaceDirect link to heading(get-v1-spaces-spaceref-details)

Get storage details for given space

response for storage details

get/v1/spaces/\{space\_ref\}/details

```
GET /api/v1/spaces/{space_ref}/details HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "dailyStorage": [
   {
    "date": "2026-01-01",
    "size": "text"
   }
  ],
  "last30DayAverage": "text",
  "totalSize": "text",
  "totalSizeInBytes": "text"
 },
 "status": "SUCCESS"
}
```
page integer · min: 1 Optional

The page to return.

limit integer · min: 1 · max: 100 Optional

The maximum number of results to return.

Default: `30`

inherited boolean Optional

The result should inherit entities from parent spaces.

Default: `false`

query string Optional

The substring which is used to filter the labels by their key.

OK

color string · enum Optional Possible values:

created integer · int64 Optional

created\_by integer · int64 Optional

description string Optional

id integer · int64 Optional

key string Optional

scope integer · int64 Optional

space\_id integer · int64 · nullable Optional

type string · enum Optional Possible values:

updated integer · int64 Optional

updated\_by integer · int64 Optional

value\_count integer · int64 Optional

Bad Request

Unauthorized

Forbidden

Not Found

Internal Server Error

get/v1/spaces/\{space\_ref\}/labels

```
GET /api/v1/spaces/{space_ref}/labels HTTP/1.1
Accept: */*
```
```
[
 {
  "color": "blue",
  "created": 1,
  "created_by": 1,
  "description": "text",
  "id": 1,
  "key": "text",
  "scope": 1,
  "space_id": 1,
  "type": "dynamic",
  "updated": 1,
  "updated_by": 1,
  "value_count": 1
 }
]
```
post

Body

201

Created

post/v1/spaces/\{space\_ref\}/labels

```
POST /api/v1/spaces/{space_ref}/labels HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 67

{
 "color": "blue",
 "description": "text",
 "key": "text",
 "type": "dynamic"
}
```
put

put/v1/spaces/\{space\_ref\}/labels

```
PUT /api/v1/spaces/{space_ref}/labels HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 134

{
 "label": {
  "color": "blue",
  "description": "text",
  "id": 1,
  "key": "text",
  "type": "dynamic"
 },
 "values": [
  {
   "color": "blue",
   "id": 1,
   "value": "text"
  }
 ]
}
```
```
{
 "label": {
  "color": "blue",
  "created": 1,
  "created_by": 1,
  "description": "text",
  "id": 1,
  "key": "text",
  "scope": 1,
  "space_id": 1,
  "type": "dynamic",
  "updated": 1,
  "updated_by": 1,
  "value_count": 1
 },
 "values": [
  {
   "color": "blue",
   "created": 1,
   "created_by": 1,
   "id": 1,
   "label_id": 1,
   "updated": 1,
   "updated_by": 1,
   "value": "text"
  }
 ]
}
```
key string Required

include\_values boolean Optional

The result should include label values.

get/v1/spaces/\{space\_ref\}/labels/\{key\}

```
GET /api/v1/spaces/{space_ref}/labels/{key} HTTP/1.1
Accept: */*
```
delete

204

```
No content
```
delete/v1/spaces/\{space\_ref\}/labels/\{key\}

```
DELETE /api/v1/spaces/{space_ref}/labels/{key} HTTP/1.1
Accept: */*
```
patch

patch/v1/spaces/\{space\_ref\}/labels/\{key\}

```
PATCH /api/v1/spaces/{space_ref}/labels/{key} HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 67

created integer Optional

created\_by integer Optional

id integer Optional

label\_id integer Optional

updated integer Optional

updated\_by integer Optional

value string Optional

get/v1/spaces/\{space\_ref\}/labels/\{key\}/values

```
GET /api/v1/spaces/{space_ref}/labels/{key}/values HTTP/1.1
Accept: */*
```
```
[
{
"color": "blue",
"created": 1,
"created_by": 1,
"id": 1,
"label_id": 1,
"updated": 1,
"updated_by": 1,
"value": "text"
}
]
```
post/v1/spaces/\{space\_ref\}/labels/\{key\}/values

```
POST /api/v1/spaces/{space_ref}/labels/{key}/values HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 31

{
"color": "blue",
"value": "text"
}
```
value string Required

delete/v1/spaces/\{space\_ref\}/labels/\{key\}/values/\{value\}

```
DELETE /api/v1/spaces/{space_ref}/labels/{key}/values/{value} HTTP/1.1
Accept: */*
```
patch/v1/spaces/\{space\_ref\}/labels/\{key\}/values/\{value\}

```
PATCH /api/v1/spaces/{space_ref}/labels/{key}/values/{value} HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 31

### List registriesDirect link to heading(get-v1-spaces-spaceref-registries)

Lists all the registries.

type string · enum Optional

Registry Type

recursive boolean Optional

Whether to list registries recursively.

**Deprecated.** Use the new `scope` parameter.
- `recursive=true` → `scope=ancestors`
- `recursive=false` → `scope=none`

scope string · enum Optional

**Scope of registries to list**
- **none** – current space only \(default\)  \* **ancestors** – current space **plus** all parent spaces  \* **descendants** – current space **plus** all child spaces
If omitted, `none` is assumed.

response for list registry

get/v1/spaces/\{space\_ref\}/registries

```
GET /api/v1/spaces/{space_ref}/registries HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "itemCount": 1,
  "meta": {
   "activeCount": 95,
   "deletedCount": 5
  },
  "pageCount": 100,
  "pageIndex": 0,
  "pageSize": 1,
  "registries": [
   {
    "artifactsCount": 1,
    "deletedAt": "text",
    "deletedBy": {
     "email": "text",
     "name": "text"
    },
    "description": "text",
    "downloadsCount": 1,
    "identifier": "text",
    "isPublic": true,
    "lastModified": "text",
    "packageType": "DOCKER",
    "path": "text",
    "registrySize": "text",
    "type": "VIRTUAL",
    "url": "text",
    "uuid": "text"
   }
  ]
 },
 "status": "SUCCESS"
}
```
| [Previous Replication](../../artifact-registry/api-reference/replication.md) | [Next Registry V3 Principals](../../artifact-registry/api-reference/registry-v3-principals.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.