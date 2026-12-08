---
title: "list-relationship-recommendations"
path: /api-reference/more-products-apis/internal-developer-portal/relationship-recommendations/list-relationship-recommendations.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lists recommendations with confidence of 0.5 or more, ordered by confidence. Paging is offset based: pass nextPageToken or previousPageToken from the previous response as pageToken to move forward or back. A pageToken is a position in the list, so send it with the same filters and order it was issued for. counts are only returned on the first page \(no pageToken\); the UI should keep them across Prev/Next.

get

Authorizations

Query parameters

pageSize integer · int32 · min: 1 · max: 100 Optional Default: `50`

pageToken string Optional

nextPageToken or previousPageToken of the previous page. A token that is malformed is ignored and the list starts from the first page, with counts.

relationshipType string\[\]Optional

Only these relationship types. Repeat the parameter for several. All types when omitted.

order string Optional

Confidence order, highest first by default.

Default: `desc`Pattern: `^(desc|asc)$`

entityRef string\[\] · max: 50 Optional

Only recommendations that have any of these entities as either endpoint \(entity-scoped list\).

entityType string\[\] · max: 50 Optional

Only recommendations whose left \(from\) entity type is one of these, e.g. glossary:artifact. Repeat the parameter for several. Any left entity type when omitted.

minConfidence number · double · max: 1 Optional

Inclusive lower bound. The 0.5 surfacing floor always applies.

maxConfidence number · double · max: 1 Optional

Inclusive upper bound.

searchTerm string · max: 200 Optional

Matches the names of either endpoint.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

One page of recommendations.

application/json

nextPageToken string Optional

Absent on the last page.

previousPageToken string Optional

Absent on the first page.

400

Unknown relationshipType, bad pageSize, or a pageToken that is invalid or belongs to other filters.

502

The query service or the relationship store is unavailable.

get/v1/relationship-recommendations

```
GET /v1/relationship-recommendations HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "items": [
  {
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
 ],
 "nextPageToken": "text",
 "previousPageToken": "text",
 "counts": {
  "PROPOSED": 1,
  "AUTO_APPROVED": 1,
  "APPROVED": 1,
  "REJECTED": 1
 }
}
```
| [Previous Count relationship recommendations per glossary entity](../../../../api-reference/more-products-apis/internal-developer-portal/relationship-recommendations/count-relationship-recommendations-per-glossary-entity.md) | [Next Review a relationship recommendation](../../../../api-reference/more-products-apis/internal-developer-portal/relationship-recommendations/review-a-relationship-recommendation.md) |

Last updated 3 minutes ago

Was this helpful?