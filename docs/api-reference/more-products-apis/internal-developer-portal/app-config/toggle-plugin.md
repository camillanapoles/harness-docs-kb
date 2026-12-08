---
title: "toggle-plugin"
path: /api-reference/more-products-apis/internal-developer-portal/app-config/toggle-plugin.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Toggle Backstage Plugin

post

Authorizations

Path parameters

plugin-id string Required

Plugin Identifier

Query parameters

enabled boolean Required

flag for checking enablement/disablement

plugin\_name string Optional

Plugin name for filtering

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

post/v1/plugin-toggle/\{plugin-id\}

```
POST /v1/plugin-toggle/{plugin-id}?enabled=true HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "app_config": {
  "config_id": "text",
  "configs": "text",
  "enabled": true,
  "enabled_disabled_at": 1,
  "created": 1,
  "updated": 1,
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
  "config_name": "text",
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
| [Previous Save Or Update Plugin Config](../../../../api-reference/more-products-apis/internal-developer-portal/app-config/save-or-update-plugin-config.md) | [Next Auth Info](../../../../api-reference/more-products-apis/internal-developer-portal/auth-info.md) |

Last updated 2 minutes ago

Was this helpful?