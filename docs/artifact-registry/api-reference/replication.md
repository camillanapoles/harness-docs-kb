---
title: "replication"
path: /artifact-registry/api-reference/replication.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### List replication rulesDirect link to heading(get-v1-replication-rules)

get

List all replication rules

Query parameters

space\_ref string Optional

Reference to the scope in which the registry exists.

Responses

200

Response for list replication rules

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

get/v1/replication/rules

```
GET /api/v1/replication/rules HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "itemCount": 1,
  "pageCount": 100,
  "pageIndex": 0,
  "pageSize": 10,
  "rules": [
   {
    "allowedPatterns": [
     "text"
    ],
    "blockedPatterns": [
     "text"
    ],
    "createdAt": "text",
    "destination": {
     "registryIdentifier": "text"
    },
    "destinationType": "Local",
    "identifier": "text",
    "modifiedAt": "text",
    "parentRef": "text",
    "source": {
     "registryIdentifier": "text"
    },
    "sourceType": "Local"
   }
  ]
 },
 "status": "SUCCESS"
}
```
### Create a replication ruleDirect link to heading(post-v1-replication-rules)

post

Create a replication rule

Body

allowedPatterns string\[\]Required

blockedPatterns string\[\]Required

destination one of Required

or

destinationType string · enum Required Possible values:

source one of Required

sourceType string · enum Required Possible values:

Response for replication rule update

post/v1/replication/rules

```
POST /api/v1/replication/rules HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 185

{
 "allowedPatterns": [
  "text"
 ],
 "blockedPatterns": [
  "text"
 ],
 "destination": {
  "registryIdentifier": "text"
 },
 "destinationType": "Local",
 "source": {
  "registryIdentifier": "text"
 },
 "sourceType": "Local"
}
```
```
{
 "data": {
  "allowedPatterns": [
   "text"
  ],
  "blockedPatterns": [
   "text"
  ],
  "createdAt": "text",
  "destination": {
   "registryIdentifier": "text"
  },
  "destinationType": "Local",
  "identifier": "text",
  "modifiedAt": "text",
  "parentRef": "text",
  "source": {
   "registryIdentifier": "text"
  },
  "sourceType": "Local"
 },
 "status": "SUCCESS"
}
```
### Get a replication ruleDirect link to heading(get-v1-replication-rules-id)

Get a replication rule

Path parameters

id string Required

get/v1/replication/rules/\{id\}

```
GET /api/v1/replication/rules/{id} HTTP/1.1
Accept: */*
```
### Update a replication ruleDirect link to heading(put-v1-replication-rules-id)

put

Update a replication rule

put/v1/replication/rules/\{id\}

```
PUT /api/v1/replication/rules/{id} HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 185

### Delete a replication ruleDirect link to heading(delete-v1-replication-rules-id)

delete

Delete a replication rule

Generic success response

delete/v1/replication/rules/\{id\}

```
DELETE /api/v1/replication/rules/{id} HTTP/1.1
Accept: */*
```
```
{
"status": "SUCCESS"
}
```
### List migration imagesDirect link to heading(get-v1-replication-rules-id-migration-images)

List migration images given an id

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

Response for list migration images

get/v1/replication/rules/\{id\}/migration/images

```
GET /api/v1/replication/rules/{id}/migration/images HTTP/1.1
Accept: */*
```
```
{
"data": {
"images": [
{
"imageId": "text",
"imageTag": "text",
"progress": 1,
"status": "text"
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
### Get migration logs for an imageDirect link to heading(get-v1-replication-rules-id-migration-images-imageid-logs)

image\_id string Required

A plain text response

text/plain; charset=utf-8

string Optional Example: `Hello, world!`

get/v1/replication/rules/\{id\}/migration/images/\{image\_id\}/logs

```
GET /api/v1/replication/rules/{id}/migration/images/{image_id}/logs HTTP/1.1
Accept: */*
```
```
Hello, world!
```
### Start migrationDirect link to heading(post-v1-replication-rules-id-migration-start)

Start migration given an id

post/v1/replication/rules/\{id\}/migration/start

```
POST /api/v1/replication/rules/{id}/migration/start HTTP/1.1
Accept: */*
```
### Stop migrationDirect link to heading(post-v1-replication-rules-id-migration-stop)

Stop migration given an id

post/v1/replication/rules/\{id\}/migration/stop

```
POST /api/v1/replication/rules/{id}/migration/stop HTTP/1.1
Accept: */*
```
| [Previous Quarantine](../../artifact-registry/api-reference/quarantine.md) | [Next Spaces](../../artifact-registry/api-reference/spaces.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.