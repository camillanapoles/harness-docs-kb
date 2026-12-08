---
title: "get-backstage-permissions"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-permissions/get-backstage-permissions.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get all backstage permissions for a given account

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/backstage-permissions

```
GET /v1/backstage-permissions HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "data": {
  "identifer": "text",
  "permissions": [
   "text"
  ],
  "user_group": "text",
  "user_groups": [
   "text"
  ],
  "created": 1,
  "updated": 1
 }
}
```
| [Previous Backstage Permissions](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-permissions.md) | [Next Create backstage Permissions](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-permissions/create-backstage-permissions.md) |

Last updated 2 minutes ago

Was this helpful?