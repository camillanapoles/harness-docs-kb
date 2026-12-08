---
title: "get-data-for-check-status-for-graph"
path: /api-reference/more-products-apis/internal-developer-portal/scores/get-data-for-check-status-for-graph.md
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

scorecard\_identifier string Optional

Identifier for scorecard

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for scorecard's score summary for graph

application/json

Response for scorecard graph summary

get/v1/scores/graph

```
GET /v1/scores/graph?entity_identifier=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "scorecard_graph_summary": [
  {
   "scorecard_identifier": "text",
   "timestamp": 1,
   "score": 1
  }
 ]
}
```
| [Previous Get Score Summary for Scorecards](../../../../api-reference/more-products-apis/internal-developer-portal/scores/get-score-summary-for-scorecards.md) | [Next Get Scores for Scorecards](../../../../api-reference/more-products-apis/internal-developer-portal/scores/get-scores-for-scorecards.md) |

Last updated 2 minutes ago

Was this helpful?