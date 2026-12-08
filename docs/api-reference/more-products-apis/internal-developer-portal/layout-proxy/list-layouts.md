---
title: "list-layouts"
path: /api-reference/more-products-apis/internal-developer-portal/layout-proxy/list-layouts.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get all layouts

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Layout response

text/plain

object · LayoutResponse Optional

get/v1/layout

```
GET /v1/layout HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{}
```
| [Previous Layout Proxy](../../../../api-reference/more-products-apis/internal-developer-portal/layout-proxy.md) | [Next Create layout](../../../../api-reference/more-products-apis/internal-developer-portal/layout-proxy/create-layout.md) |

Last updated 2 minutes ago

Was this helpful?