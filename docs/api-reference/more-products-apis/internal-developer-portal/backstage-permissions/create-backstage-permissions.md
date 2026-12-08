---
title: "create-backstage-permissions"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-permissions/create-backstage-permissions.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Creates backstage Permissions for a given account

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

201

Example response

application/json

post/v1/backstage-permissions

```
POST /v1/backstage-permissions HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 119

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
| [Previous Get Backstage Permissions](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-permissions/get-backstage-permissions.md) | [Next Updates Backstage Permission](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-permissions/updates-backstage-permission.md) |

Last updated 2 minutes ago

Was this helpful?