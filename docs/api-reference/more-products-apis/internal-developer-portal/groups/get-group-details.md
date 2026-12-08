---
title: "get-group-details"
path: /api-reference/more-products-apis/internal-developer-portal/groups/get-group-details.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Path parameters

group-identifier string Required

Query parameters

projectIdentifier string Optional

Project identifier

orgIdentifier string Optional

Organization identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/groups/\{group-identifier\}

```
GET /v1/groups/{group-identifier} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "group": {
  "name": "text",
  "description": "text",
  "icon": "text",
  "workflows": [
   {
    "name": "text",
    "description": "text",
    "kind": "text",
    "owner": "text",
    "uid": "text",
    "title": "text",
    "type": "text",
    "icon": "text"
   }
  ],
  "order": 1,
  "identifier": "text",
  "projectIdentifier": "text",
  "orgIdentifier": "text",
  "projectName": "text",
  "orgName": "text"
 }
}
```
| [Previous Groups](../../../../api-reference/more-products-apis/internal-developer-portal/groups.md) | [Next Delete a group](../../../../api-reference/more-products-apis/internal-developer-portal/groups/delete-a-group.md) |

Last updated 3 minutes ago

Was this helpful?