---
title: "list-the-glossary-relationship-types-that-can-be-written"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-relationships/list-the-glossary-relationship-types-that-can-be-written.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lists the relationship types between two glossary entity types that can be linked and unlinked through /v1/catalog/relationships: the relationship types annotated glossary that are materialized \(only those are stored as edges\) and not derived from a field of the entity. reviewable tells that recon also proposes edges of that type, so a link of an edge recon already holds promotes it.

get

Authorizations

Query parameters

entity\_type string Optional

Full entity type id \(e.g. glossary:service\). Only the types with it on either end are returned.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

The writable relationship types.

application/json

403

The caller lacks the idp\_catalog\_view permission.

502

The UDP schema service is unavailable or not configured.

get/v1/catalog/relationship-types

```
GET /v1/catalog/relationship-types HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "types": [
  {
   "id": "text",
   "name": "text",
   "leftEntityType": "text",
   "rightEntityType": "text",
   "leftToRightDisplayName": "text",
   "rightToLeftDisplayName": "text",
   "cardinality": "text",
   "reviewable": true,
   "replacesExisting": true
  }
 ]
}
```
| [Previous Link glossary entities](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-relationships/link-glossary-entities.md) | [Next Set the owner team of a glossary entity](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-relationships/set-the-owner-team-of-a-glossary-entity.md) |

Last updated 3 minutes ago

Was this helpful?