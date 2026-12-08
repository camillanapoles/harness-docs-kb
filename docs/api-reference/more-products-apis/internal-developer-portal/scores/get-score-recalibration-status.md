---
title: "get-score-recalibration-status"
path: /api-reference/more-products-apis/internal-developer-portal/scores/get-score-recalibration-status.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get status of score computation request

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Response for async scorecard recalibrate request

application/json

get/v1/scores/recalibrate/status

```
GET /v1/scores/recalibrate/status HTTP/1.1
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
 "info": {
  "start_time": 1,
  "started_by": {
   "uuid": "text",
   "name": "text",
   "email": "text"
  }
 }
}
```
| [Previous Get Scores for Scorecards](../../../../api-reference/more-products-apis/internal-developer-portal/scores/get-scores-for-scorecards.md) | [Next Trigger recalibration of scores for a scorecard](../../../../api-reference/more-products-apis/internal-developer-portal/scores/trigger-recalibration-of-scores-for-a-scorecard.md) |

Last updated 2 minutes ago

Was this helpful?