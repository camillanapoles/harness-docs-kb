---
title: "create-a-catalog-entity"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-entities/create-a-catalog-entity.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Creates an entity of a catalog type. The caller does not choose the entity id: the entity is written with a generated uniqueId and the entity store derives the entity id from it. ownerId is the entity id of a glossary:team. It is not a field of the entity: once the entity exists, the ownership relationship between the team and the entity is written to the entity store, as the type registry defines it for the type. The two writes are not atomic. If the entity is created but the relationship is not, the entity is kept and the response says so \(ownerAssigned is false\).

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

entityType string Required

Full entity type id as returned by /v1/catalog-types \(e.g. glossary:service\).

identifier string · max: 64 Required

Identifier of the entity, unique within its type and its account, org and project.

Pattern: `^[A-Za-z0-9][A-Za-z0-9_.-]*$`

name string · max: 128 Required

orgIdentifier string Optional

Org of the entity. Omit it for an account-level entity.

projectIdentifier string Optional

Project of the entity. Omit it for an account or org level entity.

lifecycle string · max: 64 Optional

tags string\[\]Optional

The complete list of tags an entity should have; it replaces the current tags. In a request, omit it to leave the tags unchanged; send an empty list to remove all tags.

ownerId string Optional

The entity id of the owning glossary:team, as returned as ownerId by /v1/catalog/entities. Omit it for an entity with no owner.

Responses

201

The entity as created, and whether its owner was assigned.

application/json

ownerAssigned boolean Optional

False only when an owner was asked for and the relationship to it could not be written.

ownerMessage string Optional

Why the owner was not assigned. Set only when ownerAssigned is false.

version integer · int64 Optional

The version of the entity, to send as expectedVersion on a first edit.

400

An invalid identifier, name, lifecycle or tag; a type that cannot be created or has no \(or more than one\) ownership relationship; or an ownerId that is not an existing team.

403

The caller lacks the idp\_catalog\_edit permission.

404

The entity type is not a catalog type of the account.

409

The entity already exists.

502

The schema service or the entity store is unavailable.

post/v1/catalog/entity

```
POST /v1/catalog/entity HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 163

{
 "entityType": "text",
 "identifier": "text",
 "name": "text",
 "orgIdentifier": "text",
 "projectIdentifier": "text",
 "lifecycle": "text",
 "tags": {
  "empty": true
 },
 "ownerId": "text"
}
```
```
{
 "entity": {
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
 },
 "ownerAssigned": true,
 "ownerMessage": "text",
 "version": 1
}
```
| [Previous Get a catalog entity](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-entities/get-a-catalog-entity.md) | [Next Update the lifecycle and tags of a catalog entity](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-entities/update-the-lifecycle-and-tags-of-a-catalog-entity.md) |

Last updated 3 minutes ago

Was this helpful?