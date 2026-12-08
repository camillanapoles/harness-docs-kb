---
title: "get-all-entityrefs-for-given-search-term"
path: /api-reference/more-products-apis/internal-developer-portal/entity-refs-lookup/get-all-entityrefs-for-given-search-term.md
depth: 4
in_degree: 1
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
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "entity-refs": [
  "text"
 ]
}
```
| [Previous Entity Refs Lookup](../../../../api-reference/more-products-apis/internal-developer-portal/entity-refs-lookup.md) | [Next Environment Proxy](../../../../api-reference/more-products-apis/internal-developer-portal/environment-proxy.md) |

Last updated 2 minutes ago

Was this helpful?