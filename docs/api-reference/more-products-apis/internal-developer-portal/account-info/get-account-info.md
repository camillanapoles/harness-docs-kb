---
title: "get-account-info"
path: /api-reference/more-products-apis/internal-developer-portal/account-info/get-account-info.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get account information for given namespace

get

Authorizations

Path parameters

namespace string Required

Backstage Namespace

Responses

200

Example response

application/json

object · NamespaceResponse Optional

get/v1/account-info/\{namespace\}

```
GET /v1/account-info/{namespace} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{}
```
| [Previous Account Info](../../../../api-reference/more-products-apis/internal-developer-portal/account-info.md) | [Next Actions](../../../../api-reference/more-products-apis/internal-developer-portal/actions.md) |

Last updated 2 minutes ago

Was this helpful?