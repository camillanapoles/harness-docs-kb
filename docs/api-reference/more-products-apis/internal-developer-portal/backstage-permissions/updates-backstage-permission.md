---
title: "updates-backstage-permission"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-permissions/updates-backstage-permission.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update Backstage Permission

put

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Example response

application/json

put/v1/backstage-permissions

```
PUT /v1/backstage-permissions HTTP/1.1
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
| [Previous Create backstage Permissions](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-permissions/create-backstage-permissions.md) | [Next Banners](../../../../api-reference/more-products-apis/internal-developer-portal/banners.md) |

Last updated 3 minutes ago

Was this helpful?