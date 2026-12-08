---
title: "update-action"
path: /api-reference/more-products-apis/internal-developer-portal/actions/update-action.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update an Action version

put

Authorizations

Path parameters

identifier string Required

version string Required

Query parameters

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

name string Required

description string Optional

inputSchema object Optional

connectorRef string Optional

delegateSelectors string\[\]Optional

category string Optional

tags string\[\]Optional

Responses

200

OK

application/json

id string Optional

accountIdentifier string Optional

identifier string Optional

name string Optional

version string Optional

status string · enum Optional Possible values:

type string · enum Optional Possible values:

createdAt integer · int64 Optional

lastUpdatedAt integer · int64 Optional

deprecatedAt integer · int64 Optional

put/v1/actions/\{identifier\}/versions/\{version\}

```
PUT /v1/actions/{identifier}/versions/{version} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 434

{
 "name": "text",
 "description": "text",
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
 ]
}
```
```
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
```
| [Previous Get Action](../../../../api-reference/more-products-apis/internal-developer-portal/actions/get-action.md) | [Next Delete Action](../../../../api-reference/more-products-apis/internal-developer-portal/actions/delete-action.md) |

Last updated 2 minutes ago

Was this helpful?