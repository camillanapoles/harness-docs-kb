---
title: "save-custom-plugin-info"
path: /api-reference/more-products-apis/internal-developer-portal/plugin-info/save-custom-plugin-info.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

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

post/v1/plugins-info

```
POST /v1/plugins-info HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 823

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
| [Previous List Available Plugins](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info/list-available-plugins.md) | [Next Plugin Info V2](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info-v2.md) |

Last updated 2 minutes ago

Was this helpful?