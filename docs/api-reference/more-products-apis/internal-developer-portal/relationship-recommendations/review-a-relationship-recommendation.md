---
title: "review-a-relationship-recommendation"
path: /api-reference/more-products-apis/internal-developer-portal/relationship-recommendations/review-a-relationship-recommendation.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Approves or rejects a single relationship recommendation. Internally this is a bulk review of one item. Returns 409 when resourceVersion no longer matches the stored relationship.

patch

Authorizations

Path parameters

recommendationId string Required

Opaque identifier of the recommendation, as returned by the list API.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

reviewStatus string · enum Required Possible values:

reviewComment string · max: 1000 Optional

resourceVersion string Required

The resourceVersion the listing returned for this recommendation. Required.

Responses

200

The review was applied, or was already in effect \(no-op\).

application/json

400

Malformed recommendationId or request.

404

The recommendation does not exist or is not surfaced.

409

resourceVersion no longer matches the stored relationship; reload and retry.

422

The transition is not allowed \(for example approving a rejected recommendation\).

patch/v1/relationship-recommendations/\{recommendationId\}

```
PATCH /v1/relationship-recommendations/{recommendationId} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 75

{
 "reviewStatus": "APPROVED",
 "reviewComment": "text",
 "resourceVersion": "text"
}
```
```
{
 "result": {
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
}
```
| [Previous List relationship recommendations](../../../../api-reference/more-products-apis/internal-developer-portal/relationship-recommendations/list-relationship-recommendations.md) | [Next Scm Data Points](../../../../api-reference/more-products-apis/internal-developer-portal/scm-data-points.md) |

Last updated 3 minutes ago

Was this helpful?