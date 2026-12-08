---
title: "unlink-glossary-entities"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-relationships/unlink-glossary-entities.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Removes up to 50 relationships between glossary entities. An edge that does not exist, or is already removed, is reported as UNCHANGED. The reviews of the edge are left as they are. The response always carries one outcome per distinct item; partial success is expected.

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

post/v1/catalog/relationships/unlink

```
POST /v1/catalog/relationships/unlink HTTP/1.1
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
| [Previous Set the owner team of a glossary entity](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-relationships/set-the-owner-team-of-a-glossary-entity.md) | [Next Catalog Types](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-types.md) |

Last updated 3 minutes ago

Was this helpful?