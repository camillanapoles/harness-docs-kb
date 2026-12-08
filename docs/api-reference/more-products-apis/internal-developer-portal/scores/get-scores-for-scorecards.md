---
title: "get-scores-for-scorecards"
path: /api-reference/more-products-apis/internal-developer-portal/scores/get-scores-for-scorecards.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Authorizations

Query parameters

entity\_identifier string Required

Identifier for entity to get the scores for score card

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for scorecards score

application/json

Response for getting only scores for scorecards

overall\_score integer · int32 Required

get/v1/scores

```
GET /v1/scores?entity_identifier=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "scorecard_scores": [
  {
   "score": 1,
   "description": "text",
   "scorecard_name": "text",
   "tier": {
    "tier_name": "text",
    "tier_group_identifier": "text",
    "tier_description": "text",
    "tier_icon": "text",
    "tier_colour": "text"
   }
  }
 ],
 "overall_score": 1
}
```
| [Previous Get Data for check status for graph](../../../../api-reference/more-products-apis/internal-developer-portal/scores/get-data-for-check-status-for-graph.md) | [Next Get score recalibration status](../../../../api-reference/more-products-apis/internal-developer-portal/scores/get-score-recalibration-status.md) |

Last updated 2 minutes ago

Was this helpful?