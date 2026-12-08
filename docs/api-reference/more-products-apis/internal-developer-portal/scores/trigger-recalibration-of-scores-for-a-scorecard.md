---
title: "trigger-recalibration-of-scores-for-a-scorecard"
path: /api-reference/more-products-apis/internal-developer-portal/scores/trigger-recalibration-of-scores-for-a-scorecard.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

API for Recalibrating the score for scorecard of entity

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Example response

application/json

post/v1/scores/recalibrate

```
POST /v1/scores/recalibrate HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 74

{
 "identifiers": {
  "scorecard_identifier": "text",
  "entity_identifier": "text"
 }
}
```
```
{
 "recalibrated_scores": {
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
}
```
| [Previous Get score recalibration status](../../../../api-reference/more-products-apis/internal-developer-portal/scores/get-score-recalibration-status.md) | [Next Scores V2](../../../../api-reference/more-products-apis/internal-developer-portal/scores-v2.md) |

Last updated 2 minutes ago

Was this helpful?