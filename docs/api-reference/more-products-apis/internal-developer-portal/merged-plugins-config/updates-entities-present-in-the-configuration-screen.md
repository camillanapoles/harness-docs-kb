---
title: "updates-entities-present-in-the-configuration-screen"
path: /api-reference/more-products-apis/internal-developer-portal/merged-plugins-config/updates-entities-present-in-the-configuration-screen.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Updates entities present in the configuration screen

put

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Response for configuration screen resources

application/json

put/v1/configuration-entities

```
PUT /v1/configuration-entities HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 222

```
{
"env_variables": [
{
"identifier": "text",
"env_name": "text",
"created": 1,
"updated": 1,
"type": "Config"
}
],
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
```
| [Previous Retrieve Merged Config for Enabled Plugins.](../../../../api-reference/more-products-apis/internal-developer-portal/merged-plugins-config/retrieve-merged-config-for-enabled-plugins.md) | [Next Plugin Info](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info.md) |

Last updated 2 minutes ago

Was this helpful?