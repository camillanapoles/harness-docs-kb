---
title: "get-kinds"
path: /api-reference/more-products-apis/internal-developer-portal/kinds/get-kinds.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Kinds.

get

Authorizations

Query parameters

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 · max: 100 Optional

Pagination: Number of items to return

Default: `10`

sort string Optional

Parameter on the basis of which sorting is done.

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

custom boolean Optional

Type of kinds to be returned

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

List of Kind response body

application/json

Kind Response Body

identifier string Required

name string Required

description string Optional

schema string Required

icon string Optional

grouping\_kind boolean Optional

get/v1/kinds

```
GET /v1/kinds HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 {
  "identifier": "text",
  "name": "text",
  "description": "text",
  "schema": "text",
  "icon": "text",
  "custom": true,
  "grouping_kind": true
 }
]
```
| [Previous Kinds](../../../../api-reference/more-products-apis/internal-developer-portal/kinds.md) | [Next Create a Kind](../../../../api-reference/more-products-apis/internal-developer-portal/kinds/create-a-kind.md) |

Last updated 3 minutes ago

Was this helpful?