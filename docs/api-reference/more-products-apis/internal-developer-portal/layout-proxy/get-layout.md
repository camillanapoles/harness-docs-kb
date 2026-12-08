---
title: "get-layout"
path: /api-reference/more-products-apis/internal-developer-portal/layout-proxy/get-layout.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Layout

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

get/v1/layout/\{layout-identifier\}

```
GET /v1/layout/{layout-identifier} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{}
```
| [Previous Delete layout](../../../../api-reference/more-products-apis/internal-developer-portal/layout-proxy/delete-layout.md) | [Next Get Layout Health](../../../../api-reference/more-products-apis/internal-developer-portal/layout-proxy/get-layout-health.md) |

Last updated 2 minutes ago

Was this helpful?