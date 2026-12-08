---
title: "get-tags-for-checks"
path: /api-reference/more-products-apis/internal-developer-portal/checks/get-tags-for-checks.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get tags for checks

get

Authorizations

Query parameters

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for check tags

application/json

tags string\[\]Optional

get/v1/checks/filters/tags

```
GET /v1/checks/filters/tags HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "tags": [
  "text"
 ]
}
```
| [Previous Get check stats for given checkId](../../../../api-reference/more-products-apis/internal-developer-portal/checks/get-check-stats-for-given-checkid.md) | [Next Validate syntax of complex check expression](../../../../api-reference/more-products-apis/internal-developer-portal/checks/validate-syntax-of-complex-check-expression.md) |

Last updated 3 minutes ago

Was this helpful?