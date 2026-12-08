---
title: "forward-delete-calls-to-requested-service"
path: /api-reference/more-products-apis/internal-developer-portal/idp-proxy-service/forward-delete-calls-to-requested-service.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Forward DELETE calls to requested service

delete

Authorizations

Path parameters

service string Required

url:.\+string Required

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/idp-proxy-service/\{service\}/\{url\}

```
DELETE /v1/idp-proxy-service/{service}/{url} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Forward POST calls to requested service](../../../../api-reference/more-products-apis/internal-developer-portal/idp-proxy-service/forward-post-calls-to-requested-service-1.md) | [Next Tier Groups](../../../../api-reference/more-products-apis/internal-developer-portal/tier-groups.md) |

Last updated 2 minutes ago

Was this helpful?