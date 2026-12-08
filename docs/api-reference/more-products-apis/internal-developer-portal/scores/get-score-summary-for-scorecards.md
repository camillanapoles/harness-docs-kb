---
title: "get-score-summary-for-scorecards"
path: /api-reference/more-products-apis/internal-developer-portal/scores/get-score-summary-for-scorecards.md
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

Example response

application/json

Response for getting list for summary of score

get/v1/scores/summary

```
GET /v1/scores/summary?entity_identifier=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "scorecards_summary": [
  {
   "scorecard_name": "text",
   "timestamp": 1,
   "score": 1,
   "checks_statuses": [
    {
     "reason": "text",
     "identifier": "text",
     "name": "text",
     "custom": true,
     "status": "PASS",
     "weight": 1,
     "failureSummary": "text",
     "evaluationData": [
      {
       "ruleExpression": "text",
       "reason": "text",
       "actualValue": "text",
       "expectedValue": "text",
       "ruleDescription": "text"
      }
     ],
     "expression": "text",
     "ruleStrategy": "text",
     "checkDescription": "text"
    }
   ],
   "description": "text",
   "scorecard_identifier": "text",
   "recalibrate_info": {
    "start_time": 1,
    "started_by": {
     "uuid": "text",
     "name": "text",
     "email": "text"
    }
   },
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
| [Previous Get Aggregated Scores for backstage entities](../../../../api-reference/more-products-apis/internal-developer-portal/scores/get-aggregated-scores-for-backstage-entities.md) | [Next Get Data for check status for graph](../../../../api-reference/more-products-apis/internal-developer-portal/scores/get-data-for-check-status-for-graph.md) |

Last updated 2 minutes ago

Was this helpful?