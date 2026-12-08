---
title: "forward-post-calls-to-requested-service"
path: /api-reference/more-products-apis/internal-developer-portal/idp-proxy-service/forward-post-calls-to-requested-service.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Forward POST calls to requested service

post

Authorizations

Path parameters

service string Required

url:.\+string Required

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

string Optional

Responses

200

OK

```
No content
```
post/v1/idp-proxy-service/\{service\}/\{url\}

```
POST /v1/idp-proxy-service/{service}/{url} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 6

"text"
```
| [Previous Forward GET calls to requested service](../../../../api-reference/more-products-apis/internal-developer-portal/idp-proxy-service/forward-get-calls-to-requested-service.md) | [Next Forward POST calls to requested service](../../../../api-reference/more-products-apis/internal-developer-portal/idp-proxy-service/forward-post-calls-to-requested-service-1.md) |

Last updated 2 minutes ago

Was this helpful?