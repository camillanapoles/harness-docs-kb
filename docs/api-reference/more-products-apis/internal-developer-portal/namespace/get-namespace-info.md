---
title: "get-namespace-info"
path: /api-reference/more-products-apis/internal-developer-portal/namespace/get-namespace-info.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get the corresponding customer namepsace using account id.

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

object · NamespaceResponse Optional

get/v1/namespace-info

```
GET /v1/namespace-info HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{}
```
| [Previous Namespace](../../../../api-reference/more-products-apis/internal-developer-portal/namespace.md) | [Next Create Namespace](../../../../api-reference/more-products-apis/internal-developer-portal/namespace/create-namespace.md) |

Last updated 2 minutes ago

Was this helpful?