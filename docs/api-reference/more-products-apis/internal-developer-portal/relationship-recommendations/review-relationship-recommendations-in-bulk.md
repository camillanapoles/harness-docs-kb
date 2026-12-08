---
title: "review-relationship-recommendations-in-bulk"
path: /api-reference/more-products-apis/internal-developer-portal/relationship-recommendations/review-relationship-recommendations-in-bulk.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Approves or rejects up to 50 relationship recommendations. Repeated recommendation IDs are processed once. The response always carries one outcome per distinct item; partial success is expected.

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

reviewStatus string · enum Required Possible values:

reviewComment string · max: 1000 Optional

Responses

200

Per-item outcomes.

application/json

400

Invalid request \(empty list, more than 50 items, or a bad review status\).

post/v1/relationship-recommendations/review

```
POST /v1/relationship-recommendations/review HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 113

{
 "reviewStatus": "APPROVED",
 "reviewComment": "text",
 "items": [
  {
   "recommendationId": "text",
   "resourceVersion": "text"
  }
 ]
}
```
```
{
 "results": [
  {
   "recommendationId": "text",
   "outcome": "UPDATED",
   "message": "text",
   "item": {
    "recommendationId": "text",
    "relationshipType": {
     "id": "text",
     "name": "text",
     "displayName": "text",
     "inverseDisplayName": "text"
    },
    "from": {
     "entityId": "text",
     "entityTypeId": "text",
     "name": "text",
     "iconUrl": "text",
     "relationshipLabel": "text",
     "source": "text",
     "visual": {
      "type": "LOGO",
      "name": "text"
     }
    },
    "to": {
     "entityId": "text",
     "entityTypeId": "text",
     "name": "text",
     "iconUrl": "text",
     "relationshipLabel": "text",
     "source": "text",
     "visual": {
      "type": "LOGO",
      "name": "text"
     }
    },
    "confidence": 1,
    "explanation": "text",
    "evidence": [
     {
      "leftField": "text",
      "leftValue": "text",
      "rightField": "text",
      "rightValue": "text",
      "method": "text"
     }
    ],
    "reviewStatus": "PROPOSED",
    "reviewedBy": "text",
    "reviewedAt": 1,
    "reviewComment": "text",
    "resourceVersion": "text"
   }
  }
 ],
 "summary": {
  "requested": 1,
  "updated": 1,
  "unchanged": 1,
  "conflicted": 1,
  "failed": 1
 }
}
```
| [Previous Relationship Recommendations](../../../../api-reference/more-products-apis/internal-developer-portal/relationship-recommendations.md) | [Next Count relationship recommendations per glossary entity](../../../../api-reference/more-products-apis/internal-developer-portal/relationship-recommendations/count-relationship-recommendations-per-glossary-entity.md) |

Last updated 1 minute ago

Was this helpful?