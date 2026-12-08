---
title: "set-the-owner-team-of-a-glossary-entity"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-relationships/set-the-owner-team-of-a-glossary-entity.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Makes a team the one owner of a glossary entity. The caller sends only the entity and the owner; the relationship type is worked out from the entity type \(the ownership type, the one that reads "owned by" from the entity towards glossary:team\), and the link is written the way /v1/catalog/relationships writes it: an edge recon already holds is approved, a new one is created, and the entity's previous owner links are rejected \(or deleted when they have no reviews\) and listed in replaced. The owner must be a team \(glossary:team\); a different owner type, or an entity type with no ownership type, is a 400. A missing entity or team is reported as the NOT\_FOUND outcome of the single result.

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

entityId string Required

entityId of the entity to own, as returned by /v1/catalog/entities.

ownerEntityId string Required

entityId of the owner, which must be a team \(glossary:team\).

comment string · max: 1000 Optional

Stored as the review comment when the link approves an existing review.

Responses

200

The outcome of the ownership link.

application/json

relationshipType string Required

leftEntityId string Required

rightEntityId string Required

outcome string · enum Required Possible values:

message string Optional

latestReviewStatus string Optional

Review status of the edge after the write; absent for unlink and when not applicable.

400

Invalid request: a blank or malformed id, an owner that is not a team, or an entity type with no ownership type.

403

The caller lacks the idp\_catalog\_edit permission.

502

The entity store or the schema service is unavailable or not configured.

post/v1/catalog/ownership

```
POST /v1/catalog/ownership HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 59

{
 "entityId": "text",
 "ownerEntityId": "text",
 "comment": "text"
}
```
```
{
 "relationshipType": "text",
 "leftEntityId": "text",
 "rightEntityId": "text",
 "outcome": "CREATED",
 "message": "text",
 "latestReviewStatus": "text",
 "replaced": [
  {
   "relationshipType": "text",
   "leftEntityId": "text",
   "rightEntityId": "text",
   "action": "text"
  }
 ]
}
```
| [Previous List the glossary relationship types that can be written](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-relationships/list-the-glossary-relationship-types-that-can-be-written.md) | [Next Unlink glossary entities](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-relationships/unlink-glossary-entities.md) |

Last updated 3 minutes ago

Was this helpful?