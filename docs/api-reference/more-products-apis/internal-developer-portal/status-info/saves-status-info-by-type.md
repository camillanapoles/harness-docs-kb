---
title: "saves-status-info-by-type"
path: /api-reference/more-products-apis/internal-developer-portal/status-info/saves-status-info-by-type.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Saves status info for the given type

post

Authorizations

Path parameters

type string Required

Status type

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

201

Example response

application/json

post/v1/status-info/\{type\}

```
POST /v1/status-info/{type} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 72

```
{
"status": {
"current_status": "COMPLETED",
"reason": "text",
"updated_at": 1
}
}
```
| [Previous Gets Status Info by type](../../../../api-reference/more-products-apis/internal-developer-portal/status-info/gets-status-info-by-type.md) | [Next Status Info V2](../../../../api-reference/more-products-apis/internal-developer-portal/status-info-v2.md) |

Last updated 2 minutes ago

Was this helpful?