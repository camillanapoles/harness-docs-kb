---
title: "get-kind"
path: /api-reference/more-products-apis/internal-developer-portal/kinds/get-kind.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Kind.

get

Authorizations

Path parameters

identifier string Required

Identifier

Query parameters

custom boolean Optional

Type of kinds to be returned

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Kind response body

application/json

name string Required

description string Optional

schema string Required

icon string Optional

grouping\_kind boolean Optional

get/v1/kinds/\{identifier\}

```
GET /v1/kinds/{identifier} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "identifier": "text",
 "name": "text",
 "description": "text",
 "schema": "text",
 "icon": "text",
 "custom": true,
 "grouping_kind": true
}
```
| [Previous Create a Kind](../../../../api-reference/more-products-apis/internal-developer-portal/kinds/create-a-kind.md) | [Next Update a Kind](../../../../api-reference/more-products-apis/internal-developer-portal/kinds/update-a-kind.md) |

Last updated 3 minutes ago

Was this helpful?