---
title: "get-a-catalog-entity"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-entities/get-a-catalog-entity.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Returns one entity of a catalog type, identified by its full type id and its entity id, both exactly as they appear on an item of /v1/catalog/entities. Both are query parameters because they contain colons.

get

Authorizations

Query parameters

entity\_type string Required

Full entity type id as returned by /v1/catalog-types \(e.g. glossary:service\).

entity\_id string Required

The entityId of the entity, as returned by /v1/catalog/entities.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

The entity.

application/json

One catalog entity. Fields other than type, identifier and updatedAt are omitted when the entity type does not have them. entityId is the row id UDP assigns to every entity.

type string Optional

Full entity type id \(e.g. glossary:service\).

identifier string Optional

Identifier of the entity, unique within its type.

name string Optional

Display name of the entity.

lifecycle string Optional

createdAt integer · int64 Optional

Epoch milliseconds.

updatedAt integer · int64 Optional

Epoch milliseconds. The list is ordered by this, newest first.

iconUrl string Optional

entityId string Optional

The row id of the entity in UDP \(e.g. glossary:service:abc\).

description string Optional

tags string\[\]Optional

ownedBy string Optional

owner string Optional

Name of the glossary:team that owns the entity through its approved owned-by relationship. Left out when the entity has no owner.

ownerId string Optional

entity\_id of the glossary:team that owns the entity. Left out when the entity has no owner.

catalogVisible boolean Optional

uniqueId string Optional

accountIdentifier string Optional

orgIdentifier string Optional

projectIdentifier string Optional

contextId string Optional

400

entity\_type or entity\_id is missing or blank, or the type cannot be read.

403

The caller lacks the idp\_catalog\_view permission.

404

The entity type is not a catalog type of the account, or it has no such entity.

502

The schema service or the query service is unavailable.

get/v1/catalog/entity

```
GET /v1/catalog/entity?entity_type=text&entity_id=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "type": "text",
 "identifier": "text",
 "name": "text",
 "lifecycle": "text",
 "createdAt": 1,
 "updatedAt": 1,
 "iconUrl": "text",
 "entityId": "text",
 "description": "text",
 "tags": [
  "text"
 ],
 "ownedBy": "text",
 "owner": "text",
 "ownerId": "text",
 "catalogVisible": true,
 "uniqueId": "text",
 "accountIdentifier": "text",
 "orgIdentifier": "text",
 "projectIdentifier": "text",
 "contextId": "text",
 "context": {
  "ANY_ADDITIONAL_PROPERTY": {}
 }
}
```
| [Previous Catalog Entities](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-entities.md) | [Next Create a catalog entity](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-entities/create-a-catalog-entity.md) |

Last updated 3 minutes ago

Was this helpful?