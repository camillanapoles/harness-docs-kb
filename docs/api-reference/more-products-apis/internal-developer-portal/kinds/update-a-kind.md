---
title: "update-a-kind"
path: /api-reference/more-products-apis/internal-developer-portal/kinds/update-a-kind.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update a Kind.

put

Authorizations

Path parameters

identifier string Required

Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Kind Update Request Body

name string Optional

Name of the kind.

description string Optional

Description of the kind.

schema string Required

Schema of the kind.

icon string Optional

Icon of the kind.

Responses

200

Kind response body

application/json

name string Required

custom boolean Optional

grouping\_kind boolean Optional

put/v1/kinds/\{identifier\}

```
PUT /v1/kinds/{identifier} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 66

{
 "name": "text",
 "description": "text",
 "schema": "text",
 "icon": "text"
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
| [Previous Get Kind](../../../../api-reference/more-products-apis/internal-developer-portal/kinds/get-kind.md) | [Next Delete a Kind](../../../../api-reference/more-products-apis/internal-developer-portal/kinds/delete-a-kind.md) |

Last updated 3 minutes ago

Was this helpful?