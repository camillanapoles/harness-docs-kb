---
title: "delete-an-aggregation-rule"
path: /api-reference/more-products-apis/internal-developer-portal/aggregation-rules/delete-an-aggregation-rule.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Delete an aggregation rule

delete

Authorizations

Path parameters

aggregation-rule-id string Required

Aggregation Rule Identifier

Query parameters

force\_delete boolean Optional

This is used if an entity need to be force deleted

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/aggregation-rules/\{aggregation-rule-id\}

```
DELETE /v1/aggregation-rules/{aggregation-rule-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update an aggregation rule](../../../../api-reference/more-products-apis/internal-developer-portal/aggregation-rules/update-an-aggregation-rule.md) | [Next Review aggregation computation targets](../../../../api-reference/more-products-apis/internal-developer-portal/aggregation-rules/review-aggregation-computation-targets.md) |

Last updated 2 minutes ago

Was this helpful?