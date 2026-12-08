---
title: "get-layout-v3"
path: /api-reference/more-products-apis/internal-developer-portal/layouts-v3/get-layout-v3.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Layout V3.

get

Authorizations

Path parameters

layout-identifier string Required

Layout Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Layout response

text/plain

object · LayoutResponse Optional

get/v3/layout/\{layout-identifier\}

```
GET /v3/layout/{layout-identifier} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{}
```
| [Previous Get Layout Health V3](../../../../api-reference/more-products-apis/internal-developer-portal/layouts-v3/get-layout-health-v3.md) | [Next Ingest layout V3](../../../../api-reference/more-products-apis/internal-developer-portal/layouts-v3/ingest-layout-v3.md) |

Last updated 2 minutes ago

Was this helpful?