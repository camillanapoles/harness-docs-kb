---
title: "get-aggregated-scores-for-backstage-entities"
path: /api-reference/more-products-apis/internal-developer-portal/scores/get-aggregated-scores-for-backstage-entities.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

kind string Required

type string Optional

owners string\[\]Optional

tags string\[\]Optional

lifecycle string\[\]Optional

scopes string\[\]Optional

Responses

200

Response for all the entity scores

application/json

Response for each entity scores

post/v1/scores/aggregate

```
POST /v1/scores/aggregate HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 102

{
 "kind": "text",
 "type": "text",
 "owners": [
  "text"
 ],
 "tags": [
  "text"
 ],
 "lifecycle": [
  "text"
 ],
 "scopes": [
  "text"
 ]
}
```
```
[
 {
  "entity": {
   "name": "text",
   "title": "text",
   "kind": "text",
   "namespace": "text",
   "scores": [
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
   ]
  }
 }
]
```
| [Previous Scores](../../../../api-reference/more-products-apis/internal-developer-portal/scores.md) | [Next Get Score Summary for Scorecards](../../../../api-reference/more-products-apis/internal-developer-portal/scores/get-score-summary-for-scorecards.md) |

Last updated 2 minutes ago

Was this helpful?