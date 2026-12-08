---
title: "update-groups"
path: /api-reference/more-products-apis/internal-developer-portal/groups/update-groups.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

put

Query parameters

projectIdentifier string Optional

Project identifier

orgIdentifier string Optional

Organization identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body object · GroupRequest\[\]

Responses

200

Example response

application/json

put/v1/groups

```
PUT /v1/groups HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 316

```
[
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
]
```
| [Previous Save a group](../../../../api-reference/more-products-apis/internal-developer-portal/groups/save-a-group.md) | [Next Get workflows for account](../../../../api-reference/more-products-apis/internal-developer-portal/groups/get-workflows-for-account.md) |

Last updated 3 minutes ago

Was this helpful?