---
title: "review-aggregation-computation-targets"
path: /api-reference/more-products-apis/internal-developer-portal/aggregation-rules/review-aggregation-computation-targets.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Resolve platform entities that will contain the aggregated values

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

scopes string\[\]Required

List of input scopes where entities are selected

Responses

200

Response for aggregation selection review

application/json

systems string\[\]Required

teams string\[\]Required

post/v1/aggregation-rules/review

```
POST /v1/aggregation-rules/review HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 56

{
 "scopes": [
  "text"
 ],
 "scopes_to_aggregate_at": [
  "ACCOUNT"
 ]
}
```
```
{
 "platform": {
  "account": {
   "include": true,
   "orgs": [
    {
     "identifier": "text",
     "include": true,
     "projects": [
      "text"
     ],
     "include_all_projects": true
    }
   ],
   "include_all_children": "ORGANIZATIONS"
  }
 },
 "systems": [
  "text"
 ],
 "teams": [
  "text"
 ]
}
```
| [Previous Delete an aggregation rule](../../../../api-reference/more-products-apis/internal-developer-portal/aggregation-rules/delete-an-aggregation-rule.md) | [Next Trigger computation for an aggregation rule](../../../../api-reference/more-products-apis/internal-developer-portal/aggregation-rules/trigger-computation-for-an-aggregation-rule.md) |

Last updated 2 minutes ago

Was this helpful?