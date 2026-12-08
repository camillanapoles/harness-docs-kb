---
title: "get-all-the-icons-from-bucket"
path: /api-reference/more-products-apis/internal-developer-portal/icons/get-all-the-icons-from-bucket.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

icons string\[\]Required

get/v1/icons

```
GET /v1/icons HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "icons": [
  "text"
 ]
}
```
| [Previous Icons](../../../../api-reference/more-products-apis/internal-developer-portal/icons.md) | [Next Idp Agent Proxy](../../../../api-reference/more-products-apis/internal-developer-portal/idp-agent-proxy.md) |

Last updated 3 minutes ago

Was this helpful?