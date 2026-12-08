---
title: "create-a-kind"
path: /api-reference/more-products-apis/internal-developer-portal/kinds/create-a-kind.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Create a Kind.

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Kind Create Request Body

identifier string Required

Identifier of the kind.

name string Optional

Name of the kind.

description string Required

Description of the kind.

schema string Required

Schema of the kind.

icon string Optional

Icon of the kind.

grouping\_kind boolean Optional

Support grouping for this kind.

Responses

201

Kind response body

application/json

name string Required

description string Optional

custom boolean Optional

post/v1/kinds

```
POST /v1/kinds HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 107

{
 "identifier": "text",
 "name": "text",
 "description": "text",
 "schema": "text",
 "icon": "text",
 "grouping_kind": true
}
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
| [Previous Get Kinds](../../../../api-reference/more-products-apis/internal-developer-portal/kinds/get-kinds.md) | [Next Get Kind](../../../../api-reference/more-products-apis/internal-developer-portal/kinds/get-kind.md) |

Last updated 3 minutes ago

Was this helpful?