---
title: "trigger-custom-plugins-build-pipeline-webhook"
path: /api-reference/more-products-apis/internal-developer-portal/custom-plugins/trigger-custom-plugins-build-pipeline-webhook.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Trigger custom plugins build pipeline webhook

post

Authorizations

Path parameters

plugin-id string Required

Plugin Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
post/v1/custom-plugins/\{plugin-id\}/trigger

```
POST /v1/custom-plugins/{plugin-id}/trigger HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Custom Plugins](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins.md) | [Next Get Custom Plugin Status Logs](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins/get-custom-plugin-status-logs.md) |

Last updated 2 minutes ago

Was this helpful?