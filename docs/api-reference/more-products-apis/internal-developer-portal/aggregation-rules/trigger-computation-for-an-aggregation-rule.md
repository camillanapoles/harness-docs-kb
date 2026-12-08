---
title: "trigger-computation-for-an-aggregation-rule"
path: /api-reference/more-products-apis/internal-developer-portal/aggregation-rules/trigger-computation-for-an-aggregation-rule.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Trigger computation for a rule. If a computation is already running for the rule, the request is rejected.

post

Authorizations

Path parameters

aggregation-rule-id string Required

Aggregation Rule Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Computation triggered successfully

```
No content
```
post/v1/aggregation-rules/\{aggregation-rule-id\}/compute

```
POST /v1/aggregation-rules/{aggregation-rule-id}/compute HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Review aggregation computation targets](../../../../api-reference/more-products-apis/internal-developer-portal/aggregation-rules/review-aggregation-computation-targets.md) | [Next Allow List](../../../../api-reference/more-products-apis/internal-developer-portal/allow-list.md) |

Last updated 2 minutes ago

Was this helpful?