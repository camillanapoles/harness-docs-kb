---
title: "count-relationship-recommendations-per-glossary-entity"
path: /api-reference/more-products-apis/internal-developer-portal/relationship-recommendations/count-relationship-recommendations-per-glossary-entity.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Recommendations per review status for each of the given glossary entities, counting the newest review of every recommendation with confidence of 0.5 or more. Every requested entity is returned, with zeros when it has no recommendations.

get

Authorizations

Query parameters

entityRef string\[\] · min: 1 · max: 50 Required

Glossary entity ids \(glossary:<type>:<id>\). At least one is required.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Counts per requested entity, in request order.

application/json

400

No entityRef, or an entityRef that is not a glossary entity.

502

The query service is unavailable.

get/v1/relationship-recommendations/entity-counts

```
GET /v1/relationship-recommendations/entity-counts?entityRef=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "items": [
  {
   "entityRef": "text",
   "counts": {
    "PROPOSED": 1,
    "AUTO_APPROVED": 1,
    "APPROVED": 1,
    "REJECTED": 1
   }
  }
 ]
}
```
| [Previous Review relationship recommendations in bulk](../../../../api-reference/more-products-apis/internal-developer-portal/relationship-recommendations/review-relationship-recommendations-in-bulk.md) | [Next List relationship recommendations](../../../../api-reference/more-products-apis/internal-developer-portal/relationship-recommendations/list-relationship-recommendations.md) |

Last updated 3 minutes ago

Was this helpful?