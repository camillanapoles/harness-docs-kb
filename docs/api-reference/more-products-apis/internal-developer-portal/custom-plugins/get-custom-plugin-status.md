---
title: "get-custom-plugin-status"
path: /api-reference/more-products-apis/internal-developer-portal/custom-plugins/get-custom-plugin-status.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get custom plugin status for given plugin\_id

get

Authorizations

Path parameters

plugin-id string Required

Plugin Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response containing build status of custom plugin

application/json

get/v1/custom-plugins/\{plugin-id\}/status

```
GET /v1/custom-plugins/{plugin-id}/status HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "plugin_status": {
  "status": "text",
  "error": "text",
  "account_id": "text",
  "org_id": "text",
  "project_id": "text",
  "pipeline_id": "text",
  "key": "text"
 }
}
```
| [Previous Get Custom Plugin Status Logs](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins/get-custom-plugin-status-logs.md) | [Next Merged Plugins Config](../../../../api-reference/more-products-apis/internal-developer-portal/merged-plugins-config.md) |

Last updated 2 minutes ago

Was this helpful?