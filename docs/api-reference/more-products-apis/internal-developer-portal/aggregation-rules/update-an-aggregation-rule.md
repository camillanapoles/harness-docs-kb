---
title: "update-an-aggregation-rule"
path: /api-reference/more-products-apis/internal-developer-portal/aggregation-rules/update-an-aggregation-rule.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update an aggregation rule

put

Authorizations

Path parameters

aggregation-rule-id string Required

Aggregation Rule Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Default response for Save/Edit operations

application/json

status string Required

put/v1/aggregation-rules/\{aggregation-rule-id\}

```
PUT /v1/aggregation-rules/{aggregation-rule-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 403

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
  "entity_selection_criteria": {
   "scopes": [
    "text"
   ],
   "kind": "text",
   "type": "text",
   "owners": [
    "text"
   ],
   "tags": [
    "text"
   ],
   "lifecycles": [
    "text"
   ]
  },
  "last_computed_status": "CALCULATING",
  "last_computed_at": 1,
  "last_error_message": "text",
  "aggregation_type": "METRIC"
 }
}
```
```
{
 "status": "text"
}
```
| [Previous Get an aggregation rule](../../../../api-reference/more-products-apis/internal-developer-portal/aggregation-rules/get-an-aggregation-rule.md) | [Next Delete an aggregation rule](../../../../api-reference/more-products-apis/internal-developer-portal/aggregation-rules/delete-an-aggregation-rule.md) |

Last updated 2 minutes ago

Was this helpful?