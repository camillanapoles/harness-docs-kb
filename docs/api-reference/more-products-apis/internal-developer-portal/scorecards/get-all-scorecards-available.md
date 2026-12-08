---
title: "get-all-scorecards-available"
path: /api-reference/more-products-apis/internal-developer-portal/scorecards/get-all-scorecards-available.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get all scorecards available

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for all scorecards available

application/json

get/v1/scorecards

```
GET /v1/scorecards HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 {
  "scorecard": {
   "name": "text",
   "identifier": "text",
   "description": "text",
   "checks": [
    {
     "identifier": "text",
     "name": "text",
     "description": "text",
     "expression": "text",
     "tags": [
      "text"
     ],
     "custom": true,
     "rule_description": "text"
    }
   ],
   "published": true,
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
  }
 }
]
```
| [Previous Scorecards](../../../../api-reference/more-products-apis/internal-developer-portal/scorecards.md) | [Next Create scorecard](../../../../api-reference/more-products-apis/internal-developer-portal/scorecards/create-scorecard.md) |

Last updated 2 minutes ago

Was this helpful?