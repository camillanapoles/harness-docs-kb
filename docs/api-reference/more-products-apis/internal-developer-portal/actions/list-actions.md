---
title: "list-actions"
path: /api-reference/more-products-apis/internal-developer-portal/actions/list-actions.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

List Action entities with pagination and filters

get

Authorizations

Query parameters

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 Optional

Pagination: Number of items to return

status string Optional

category string Optional

searchTerm string Optional

sort string Optional

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

OK

application/json

id string Optional

accountIdentifier string Optional

identifier string Optional

name string Optional

description string Optional

version string Optional

status string · enum Optional Possible values:

type string · enum Optional Possible values:

inputSchema object Optional

connectorRef string Optional

delegateSelectors string\[\]Optional

tags string\[\]Optional

createdAt integer · int64 Optional

lastUpdatedAt integer · int64 Optional

deprecatedAt integer · int64 Optional

get/v1/actions

```
GET /v1/actions HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 {
  "id": "text",
  "accountIdentifier": "text",
  "orgIdentifier": "text",
  "projectIdentifier": "text",
  "identifier": "text",
  "name": "text",
  "description": "text",
  "version": "text",
  "status": "DRAFT",
  "type": "HTTP",
  "inputSchema": {},
  "outputMapping": {
   "ANY_ADDITIONAL_PROPERTY": "text"
  },
  "httpConfig": {
   "method": "GET",
   "path": "text",
   "url": "text",
   "queryParams": {
    "ANY_ADDITIONAL_PROPERTY": "text"
   },
   "headers": {
    "ANY_ADDITIONAL_PROPERTY": "text"
   },
   "body": "text",
   "timeoutMs": 1,
   "expectedStatusCodes": [
    "text"
   ]
  },
  "builtinConfig": {
   "handler": "text"
  },
  "connectorRef": "text",
  "delegateSelectors": [
   "text"
  ],
  "category": "text",
  "tags": [
   "text"
  ],
  "createdAt": 1,
  "lastUpdatedAt": 1,
  "deprecatedAt": 1
 }
]
```
| [Previous Change Action Status](../../../../api-reference/more-products-apis/internal-developer-portal/actions/change-action-status.md) | [Next Create Action](../../../../api-reference/more-products-apis/internal-developer-portal/actions/create-action.md) |

Last updated 2 minutes ago

Was this helpful?