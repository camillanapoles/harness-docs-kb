---
title: "get-scorecard-stats-for-given-scorecardid"
path: /api-reference/more-products-apis/internal-developer-portal/scorecards/get-scorecard-stats-for-given-scorecardid.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get scorecard stats for given scorecardId

get

Authorizations

Path parameters

scorecard-id string Required

Scorecard Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for scorecard stats

application/json

ScorecardStatsResponse

name string Required

timestamp integer · int64 Optional

get/v1/scorecards/\{scorecard-id\}/stats

```
GET /v1/scorecards/{scorecard-id}/stats HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "name": "text",
 "timestamp": 1,
 "stats": [
  {
   "name": "text",
   "namespace": "text",
   "owner": "text",
   "system": "text",
   "kind": "text",
   "type": "text",
   "score": 1,
   "tier": {
    "tier_name": "text",
    "tier_group_identifier": "text",
    "tier_description": "text",
    "tier_icon": "text",
    "tier_colour": "text"
   }
  }
 ]
}
```
| [Previous Get all entity facets for given kind](../../../../api-reference/more-products-apis/internal-developer-portal/scorecards/get-all-entity-facets-for-given-kind.md) | [Next Scores](../../../../api-reference/more-products-apis/internal-developer-portal/scores.md) |

Last updated 2 minutes ago

Was this helpful?