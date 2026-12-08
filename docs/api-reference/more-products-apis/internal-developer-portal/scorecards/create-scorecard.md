---
title: "create-scorecard"
path: /api-reference/more-products-apis/internal-developer-portal/scorecards/create-scorecard.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Create scorecard

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

201

Default response for Save/Edit operations

application/json

status string Required

post/v1/scorecards

```
POST /v1/scorecards HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 525

{
 "scorecard": {
  "name": "text",
  "identifier": "text",
  "description": "text",
  "filter": {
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
  },
  "weightage_strategy": "EQUAL_WEIGHTS",
  "published": true,
  "on_demand": true,
  "checks_missing": [
   "text"
  ],
  "components": 1,
  "percentage": 1,
  "tier_group_identifier": "text",
  "tier_analytics": [
   {
    "tier_name": "text",
    "min_score": 1,
    "max_score": 1,
    "tier_colour": "text",
    "component_count": 1,
    "percentage": 1
   }
  ]
 },
 "checks": [
  {
   "identifier": "text",
   "weightage": 1,
   "custom": true
  }
 ]
}
```
```
{
 "status": "text"
}
```
| [Previous Get all scorecards available](../../../../api-reference/more-products-apis/internal-developer-portal/scorecards/get-all-scorecards-available.md) | [Next Get scorecard details for given scorecardId](../../../../api-reference/more-products-apis/internal-developer-portal/scorecards/get-scorecard-details-for-given-scorecardid.md) |

Last updated 2 minutes ago

Was this helpful?