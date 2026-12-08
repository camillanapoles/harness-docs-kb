---
title: "update-the-lifecycle-and-tags-of-a-catalog-entity"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-entities/update-the-lifecycle-and-tags-of-a-catalog-entity.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Changes the lifecycle of an entity and replaces its tags, in one call. Only what the body names is changed. tags is the complete list the entity should end up with: tags not in it are removed, an empty list removes all of them, and omitting it leaves the tags alone. The change is written through the entity store, so a read of the entity \(which comes from the query service\) can lag a moment behind. If the entity is changed by someone else at the same moment the call is retried on the new state; with expectedVersion it is not retried but answered with 409.

patch

Authorizations

Query parameters

entity\_type string Required

Full entity type id as returned by /v1/catalog-types \(e.g. glossary:service\).

entity\_id string Required

The entityId of the entity, as returned by /v1/catalog/entities.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

At least one of lifecycle and tags is required.

lifecycle string · max: 64 Optional

The new lifecycle. Left unchanged when omitted; it cannot be blank.

tags string\[\]Optional

The complete list of tags an entity should have; it replaces the current tags. In a request, omit it to leave the tags unchanged; send an empty list to remove all tags.

expectedVersion integer · int64 Optional

The version returned by an earlier update of this entity. When given, the update is only made if the entity is still at that version, and is answered with 409 otherwise. Omit it to edit whatever is current.

Responses

200

The entity after the update.

application/json

entityType string Optional

entityId string Optional

lifecycle string Optional

version integer · int64 Optional

The version of the entity after the update. Send it as expectedVersion to guard a next edit.

updated boolean Optional

False when the entity already had this lifecycle and these tags, so nothing was written.

400

Nothing to update, an invalid lifecycle or tag, too many tags, or a type that has no lifecycle or no editable tags.

403

The caller lacks the idp\_catalog\_edit permission.

404

The entity type is not a catalog type of the account, or it has no such entity.

409

The entity changed since expectedVersion, or kept changing while the update was retried.

502

The schema service or the entity store is unavailable.

patch/v1/catalog/entity

```
PATCH /v1/catalog/entity?entity_type=text&entity_id=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 62

{
 "lifecycle": "text",
 "tags": {
  "empty": true
 },
 "expectedVersion": 1
}
```
```
{
 "entityType": "text",
 "entityId": "text",
 "lifecycle": "text",
 "tags": [
  "text"
 ],
 "version": 1,
 "updated": true
}
```
| [Previous Create a catalog entity](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-entities/create-a-catalog-entity.md) | [Next Catalog metrics](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-entities/catalog-metrics.md) |

Last updated 3 minutes ago

Was this helpful?