---
title: "link-glossary-entities"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-relationships/link-glossary-entities.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Creates up to 50 relationships between glossary entities. An edge that was unlinked before is brought back. An edge that already exists is promoted: its latest review is approved, and so is the edge itself, even when it was REJECTED; one that is already approved is left as it is. Repeated edges are processed once. For a type where an entity can have only one partner \(ownership: one owner team per entity\), the new link is written first and then every other link of that entity is marked REJECTED \(its latest review too, so recon does not propose it again\), or deleted when the link has no reviews \(a manual link\) or its type has no review status; the response lists them in replaced. When several items of one request link the same such entity, the last one wins and the earlier ones are SUPERSEDED. The response always carries one outcome per distinct item; partial success is expected.

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

comment string · max: 1000 Optional

Stored as the review comment when a link approves an existing review. Ignored by unlink.

Responses

200

Per-item outcomes.

application/json

400

Invalid request \(empty list, more than 50 items, or a blank field\).

403

The caller lacks the idp\_catalog\_edit permission.

502

The entity store or the schema service is unavailable or not configured.

post/v1/catalog/relationships

```
POST /v1/catalog/relationships HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 101

{
 "comment": "text",
 "items": [
  {
   "relationshipType": "text",
   "leftEntityId": "text",
   "rightEntityId": "text"
  }
 ]
}
```
```
{
 "results": [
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
 ],
 "summary": {
  "requested": 1,
  "applied": 1,
  "unchanged": 1,
  "conflicted": 1,
  "failed": 1,
  "superseded": 1
 }
}
```
| [Previous Catalog Relationships](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-relationships.md) | [Next List the glossary relationship types that can be written](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-relationships/list-the-glossary-relationship-types-that-can-be-written.md) |

Last updated 3 minutes ago

Was this helpful?