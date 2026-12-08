---
title: "update-a-banner"
path: /api-reference/more-products-apis/internal-developer-portal/banners/update-a-banner.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update a banner

put

Authorizations

Path parameters

banner-id string Required

Banner Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Response for banner details

application/json

put/v1/entity-banners/\{banner-id\}

```
PUT /v1/entity-banners/{banner-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 323

```
{
"banner": {
"identifier": "text",
"name": "text",
"title": "text",
"message": "text",
"intent": "INFORMATIONAL",
"enabled": true,
"call_to_action": {
"label": "text",
"url": "text"
},
"target_entity_refs": [
"text"
],
"start_time": 1,
"end_time": 1,
"cron_expression": "text",
"duration_minutes": 1,
"timezone": "text",
"created_at": 1,
"last_modified_at": 1
}
}
```
| [Previous Get a banner](../../../../api-reference/more-products-apis/internal-developer-portal/banners/get-a-banner.md) | [Next Delete a banner](../../../../api-reference/more-products-apis/internal-developer-portal/banners/delete-a-banner.md) |

Last updated 3 minutes ago

Was this helpful?