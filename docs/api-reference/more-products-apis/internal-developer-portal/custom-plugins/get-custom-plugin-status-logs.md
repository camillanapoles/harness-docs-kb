---
title: "get-custom-plugin-status-logs"
path: /api-reference/more-products-apis/internal-developer-portal/custom-plugins/get-custom-plugin-status-logs.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get custom plugin status logs

get

Authorizations

Query parameters

account\_id string Optional

Identifier field of the account the resource is scoped to

org\_id string Optional

Identifier field of the organisation the resource is scoped to

project\_id string Optional

Identifier field of the project the resource is scoped to

pipeline\_id string Optional

Identifier field of the pipeline

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Log-Key string Optional

Key required to make request from log service client

Responses

200

Shared Response

text/plain

object Optional

get/v1/custom-plugins/logs

```
GET /v1/custom-plugins/logs HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{}
```
| [Previous Trigger custom plugins build pipeline webhook](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins/trigger-custom-plugins-build-pipeline-webhook.md) | [Next Get Custom Plugin Status](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins/get-custom-plugin-status.md) |

Last updated 2 minutes ago

Was this helpful?