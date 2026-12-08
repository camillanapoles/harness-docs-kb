---
title: "forward-get-calls-to-requested-service"
path: /api-reference/more-products-apis/internal-developer-portal/idp-proxy-service/forward-get-calls-to-requested-service.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Forward GET calls to requested service

get

Authorizations

Path parameters

service string Required

url:.\+string Required

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

OK

```
No content
```
get/v1/idp-proxy-service/\{service\}/\{url\}

```
GET /v1/idp-proxy-service/{service}/{url} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Idp Proxy Service](../../../../api-reference/more-products-apis/internal-developer-portal/idp-proxy-service.md) | [Next Forward POST calls to requested service](../../../../api-reference/more-products-apis/internal-developer-portal/idp-proxy-service/forward-post-calls-to-requested-service.md) |

Last updated 2 minutes ago

Was this helpful?