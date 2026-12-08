---
title: "retrieve-merged-config-for-enabled-plugins"
path: /api-reference/more-products-apis/internal-developer-portal/merged-plugins-config/retrieve-merged-config-for-enabled-plugins.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

API for retriving merged configs for enabled plugin of account.

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Merged Config for all Enabled Plugins Response.

application/json

get/v1/merged-plugins-config

```
GET /v1/merged-plugins-config HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "merged_config": {
  "config": "text",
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
| [Previous Merged Plugins Config](../../../../api-reference/more-products-apis/internal-developer-portal/merged-plugins-config.md) | [Next Updates entities present in the configuration screen](../../../../api-reference/more-products-apis/internal-developer-portal/merged-plugins-config/updates-entities-present-in-the-configuration-screen.md) |

Last updated 2 minutes ago

Was this helpful?