---
title: "get-all-entityrefs-for-given-search-term"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/get-all-entityrefs-for-given-search-term.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get all entityRefs for given search term

get

Authorizations

Query parameters

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for entity refs

application/json

entity-refs string\[\]Optional

get/v1/entity-refs

```
GET /v1/entity-refs HTTP/1.1
Host: idp-service-5757d5875c-2sh4b
Accept: */*
```
```
{
 "entity-refs": [
  "text"
 ]
}
```
| [Previous Delete entities for given custom property](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/delete-entities-for-given-custom-property.md) | [Next Toggle catalog custom properties](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/toggle-catalog-custom-properties.md) |

Last updated 6 days ago

Was this helpful?