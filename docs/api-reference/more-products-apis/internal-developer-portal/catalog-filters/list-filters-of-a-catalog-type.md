---
title: "list-filters-of-a-catalog-type"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-filters/list-filters-of-a-catalog-type.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lists the filters the given catalog type can be filtered by, keyed by filter name. CUSTOM filters \(team, name, last\_updated\_after, last\_updated\_before\) have their values supplied by the caller. DATA filters \(lifecycle, tags\) carry the distinct values found in UDP, read page by page; a DATA filter is only returned when the type has that field, and one whose values could not be fetched is returned without values.

get

Authorizations

Query parameters

entity\_type string Optional

Full entity type id as returned by /v1/catalog-types \(e.g. glossary:service\). When omitted, the filters span all catalog types: entity\_type lists them, and lifecycle and tags are the union over all of them. When given, entity\_type is returned empty.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Filters keyed by filter name.

application/json

Filters of a catalog type keyed by filter name.

empty boolean Optional

403

The caller lacks the idp\_catalog\_view permission.

404

The entity type is not a catalog type of the account.

502

The UDP schema service is unavailable or not configured.

get/v1/catalog-types/filters

```
GET /v1/catalog-types/filters HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "empty": true,
 "ANY_ADDITIONAL_PROPERTY": {
  "type": "CUSTOM",
  "icon": "text",
  "values": [
   {
    "value": "text",
    "label": "text"
   }
  ]
 }
}
```
| [Previous Catalog Filters](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-filters.md) | [Next Catalog Relationships](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-relationships.md) |

Last updated 3 minutes ago

Was this helpful?