---
title: "get-all-aggregation-rules"
path: /api-reference/more-products-apis/internal-developer-portal/aggregation-rules/get-all-aggregation-rules.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

List aggregation rules

get

Authorizations

Query parameters

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 Optional

Pagination: Number of items to return

sort string Optional

Parameter on the basis of which sorting is done.

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for all aggregation rules available

application/json

get/v1/aggregation-rules

```
GET /v1/aggregation-rules HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 {
  "aggregation_rule": {
   "identifier": "text",
   "name": "text",
   "description": "text",
   "field_for_agg": "text",
   "agg_formula": "SUM",
   "scopes_to_aggregate_at": [
    "ACCOUNT"
   ],
   "last_computed_status": "CALCULATING",
   "last_computed_at": 1,
   "last_error_message": "text",
   "aggregation_type": "METRIC"
  }
 }
]
```
| [Previous Aggregation Rules](../../../../api-reference/more-products-apis/internal-developer-portal/aggregation-rules.md) | [Next Create an aggregation rule](../../../../api-reference/more-products-apis/internal-developer-portal/aggregation-rules/create-an-aggregation-rule.md) |

Last updated 2 minutes ago

Was this helpful?