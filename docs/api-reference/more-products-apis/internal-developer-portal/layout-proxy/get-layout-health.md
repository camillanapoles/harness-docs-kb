---
title: "get-layout-health"
path: /api-reference/more-products-apis/internal-developer-portal/layout-proxy/get-layout-health.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Layout Health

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

get/v1/layout/health

```
GET /v1/layout/health HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{}
```
| [Previous Get layout](../../../../api-reference/more-products-apis/internal-developer-portal/layout-proxy/get-layout.md) | [Next Ingest plugin layout](../../../../api-reference/more-products-apis/internal-developer-portal/layout-proxy/ingest-plugin-layout.md) |

Last updated 2 minutes ago

Was this helpful?