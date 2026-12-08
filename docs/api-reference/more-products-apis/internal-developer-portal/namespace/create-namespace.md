---
title: "create-namespace"
path: /api-reference/more-products-apis/internal-developer-portal/namespace/create-namespace.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Create Namespace from accountId

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

object · NamespaceResponse Optional

post/v1/namespace-info

```
POST /v1/namespace-info HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{}
```
| [Previous Get Namespace Info](../../../../api-reference/more-products-apis/internal-developer-portal/namespace/get-namespace-info.md) | [Next Update Namespace Info](../../../../api-reference/more-products-apis/internal-developer-portal/namespace/update-namespace-info.md) |

Last updated 2 minutes ago

Was this helpful?