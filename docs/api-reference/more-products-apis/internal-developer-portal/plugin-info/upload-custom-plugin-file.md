---
title: "upload-custom-plugin-file"
path: /api-reference/more-products-apis/internal-developer-portal/plugin-info/upload-custom-plugin-file.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Authorizations

Path parameters

plugin-id string Required

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

file\_type string Optional

Responses

200

Example response

application/json

post/v1/plugins-info/\{plugin-id\}/file

```
POST /v1/plugins-info/{plugin-id}/file HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: multipart/form-data
Accept: */*
Content-Length: 258

{
 "file_type": "text",
 "file": {
  "type": "text",
  "parameters": {
   "ANY_ADDITIONAL_PROPERTY": "text"
  },
  "fileName": "text",
  "creationDate": "2026-01-01T00:00:00.000Z",
  "modificationDate": "2026-01-01T00:00:00.000Z",
  "readDate": "2026-01-01T00:00:00.000Z",
  "size": 1,
  "name": "text"
 }
}
```
```
{
 "info": {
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
  ],
  "artifact": {
   "type": "NPM",
   "url": "text"
  },
  "package_name": "text"
 }
}
```
| [Previous Plugin Info](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info.md) | [Next Delete plugin file](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info/delete-plugin-file.md) |

Last updated 2 minutes ago

Was this helpful?