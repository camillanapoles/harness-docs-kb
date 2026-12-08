---
title: "get-tier-group-details"
path: /api-reference/more-products-apis/internal-developer-portal/tier-groups/get-tier-group-details.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get tier group details for the given identifier

get

Authorizations

Path parameters

tier-group-id string Required

Tier Group Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for tier group details

application/json

get/v1/tier-groups/\{tier-group-id\}

```
GET /v1/tier-groups/{tier-group-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "tier_group": {
  "identifier": "text",
  "name": "text",
  "description": "text",
  "tiers": [
   {
    "name": "text",
    "description": "text",
    "icon": "text",
    "colour": "text",
    "min_score": 1,
    "max_score": 1
   }
  ]
 }
}
```
| [Previous Create a tier group](../../../../api-reference/more-products-apis/internal-developer-portal/tier-groups/create-a-tier-group.md) | [Next Update tier group](../../../../api-reference/more-products-apis/internal-developer-portal/tier-groups/update-tier-group.md) |

Last updated 2 minutes ago

Was this helpful?