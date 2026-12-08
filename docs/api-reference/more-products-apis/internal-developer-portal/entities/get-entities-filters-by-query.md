---
title: "get-entities-filters-by-query"
path: /api-reference/more-products-apis/internal-developer-portal/entities/get-entities-filters-by-query.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Query parameters

accountIdentifier string Required

Account identifier

kind string Optional

Kinds on which the Entities are filtered.

scopes string Optional

Filter entities on the scopes

filter string Optional

Filter sets that get matched

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

entity\_refs string\[\]Optional

Responses

200

List of Entity Filters response body

application/json

Entity Filters Response Body

values object Optional

post/v1/entities/filters

```
POST /v1/entities/filters?accountIdentifier=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 24

{
 "entity_refs": [
  "text"
 ]
}
```
```
[
 {
  "filter": "text",
  "values": {}
 }
]
```
| [Previous Get Entities Filters](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entities-filters.md) | [Next Get Entities Groups](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entities-groups.md) |

Last updated 2 minutes ago

Was this helpful?