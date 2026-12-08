---
title: "create-a-tier-group"
path: /api-reference/more-products-apis/internal-developer-portal/tier-groups/create-a-tier-group.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Create a tier group with score ranges

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

201

Response for tier group details

application/json

post/v1/tier-groups

```
POST /v1/tier-groups HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 176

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
| [Previous Get all tier groups](../../../../api-reference/more-products-apis/internal-developer-portal/tier-groups/get-all-tier-groups.md) | [Next Get tier group details](../../../../api-reference/more-products-apis/internal-developer-portal/tier-groups/get-tier-group-details.md) |

Last updated 2 minutes ago

Was this helpful?