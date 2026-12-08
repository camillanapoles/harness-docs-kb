---
title: "gets-status-info-by-type"
path: /api-reference/more-products-apis/internal-developer-portal/status-info/gets-status-info-by-type.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get status info for the given type

get

Authorizations

Path parameters

type string Required

Status type

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/status-info/\{type\}

```
GET /v1/status-info/{type} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "status": {
  "current_status": "COMPLETED",
  "reason": "text",
  "updated_at": 1
 }
}
```
| [Previous Status Info](../../../../api-reference/more-products-apis/internal-developer-portal/status-info.md) | [Next Saves Status Info by type](../../../../api-reference/more-products-apis/internal-developer-portal/status-info/saves-status-info-by-type.md) |

Last updated 2 minutes ago

Was this helpful?