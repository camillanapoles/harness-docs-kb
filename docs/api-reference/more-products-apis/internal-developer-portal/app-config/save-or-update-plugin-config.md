---
title: "save-or-update-plugin-config"
path: /api-reference/more-products-apis/internal-developer-portal/app-config/save-or-update-plugin-config.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Save or Update Plugin Config

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Example response

application/json

post/v1/app-config

```
POST /v1/app-config HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 410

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
| [Previous Get Merged App Config for Account](../../../../api-reference/more-products-apis/internal-developer-portal/app-config/get-merged-app-config-for-account.md) | [Next Toggle Plugin](../../../../api-reference/more-products-apis/internal-developer-portal/app-config/toggle-plugin.md) |

Last updated 2 minutes ago

Was this helpful?