---
title: "get-plugin"
path: /api-reference/more-products-apis/internal-developer-portal/plugin-info/get-plugin.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get plugin details for given pluginId

get

Authorizations

Path parameters

plugin-id string Required

Plugin Identifier

Query parameters

meta boolean Optional

Custom plugin metadata

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/plugins-info/\{plugin-id\}

```
GET /v1/plugins-info/{plugin-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "plugin": {
  "plugin_details": {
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
  },
  "config": "text",
  "exports": {
   "pages": 1,
   "tab_contents": 1,
   "cards": 1,
   "default_entity_types": [
    "text"
   ],
   "export_details": [
    {
     "type": "text",
     "name": "text",
     "add_by_default": true,
     "default_route": "text",
     "layout_schema_specs": {}
    }
   ]
  },
  "env_variables": [
   {
    "identifier": "text",
    "env_name": "text",
    "created": 1,
    "updated": 1,
    "type": "Config",
    "harness_secret_identifier": "text",
    "is_deleted": true
   }
  ],
  "saved": true,
  "proxy": [
   {
    "host": "text",
    "proxy": true,
    "selectors": [
     "text"
    ],
    "identifier": "text",
    "pluginId": "text",
    "healthCheckPath": "text"
   }
  ]
 }
}
```
| [Previous Delete plugin file](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info/delete-plugin-file.md) | [Next Update custom plugin info](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info/update-custom-plugin-info.md) |

Last updated 2 minutes ago

Was this helpful?