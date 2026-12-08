---
title: "get-kind-schema"
path: /api-reference/more-products-apis/internal-developer-portal/kinds/get-kind-schema.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Kind Schema.

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Kind schema response body

application/json

schema string Required

get/v1/kinds/schema

```
GET /v1/kinds/schema HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "schema": "text"
}
```
| [Previous Delete a Kind](../../../../api-reference/more-products-apis/internal-developer-portal/kinds/delete-a-kind.md) | [Next Validate kind schema](../../../../api-reference/more-products-apis/internal-developer-portal/kinds/validate-kind-schema.md) |

Last updated 3 minutes ago

Was this helpful?