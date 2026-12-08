---
title: "list-available-backstage-plugins"
path: /api-reference/more-products-apis/internal-developer-portal/plugin-info/list-available-backstage-plugins.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get all backstage plugins available

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/backstage-plugins-info

```
GET /v1/backstage-plugins-info HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 {
  "plugin": {
   "id": "text",
   "name": "text",
   "created_by": "text",
   "icon_url": "text",
   "description": "text",
   "category": "text",
   "source": "text",
   "image_url": "text",
   "images": [
    "text"
   ],
   "documentation": "text",
   "core": true,
   "enabled": true,
   "plugin_type": "DEFAULT"
  }
 }
]
```
| [Previous Delete custom plugin info](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info/delete-custom-plugin-info.md) | [Next Get all plugin requests for an account](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info/get-all-plugin-requests-for-an-account.md) |

Last updated 2 minutes ago

Was this helpful?