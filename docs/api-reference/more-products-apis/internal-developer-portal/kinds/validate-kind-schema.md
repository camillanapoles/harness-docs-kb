---
title: "validate-kind-schema"
path: /api-reference/more-products-apis/internal-developer-portal/kinds/validate-kind-schema.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Validate kind schema.

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Kind Schema Validate Request Body

schema string Required

Schema of the kind.

Responses

204

```
No content
```
post/v1/kinds/schema/validate

```
POST /v1/kinds/schema/validate HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 17

{
 "schema": "text"
}
```
| [Previous Get Kind Schema](../../../../api-reference/more-products-apis/internal-developer-portal/kinds/get-kind-schema.md) | [Next Kubernetes Data Points](../../../../api-reference/more-products-apis/internal-developer-portal/kubernetes-data-points.md) |

Last updated 3 minutes ago

Was this helpful?