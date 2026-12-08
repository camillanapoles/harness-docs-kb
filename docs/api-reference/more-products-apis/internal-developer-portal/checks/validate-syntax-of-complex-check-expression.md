---
title: "validate-syntax-of-complex-check-expression"
path: /api-reference/more-products-apis/internal-developer-portal/checks/validate-syntax-of-complex-check-expression.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Validate syntax of complex check expression

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

expression string Optional

Responses

200

Default response for complex check expression validation

application/json

isValid boolean Optional

post/v1/checks/expression-validate

```
POST /v1/checks/expression-validate HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 21

{
 "expression": "text"
}
```
```
{
 "isValid": true
}
```
| [Previous Get tags for checks](../../../../api-reference/more-products-apis/internal-developer-portal/checks/get-tags-for-checks.md) | [Next Connector Info](../../../../api-reference/more-products-apis/internal-developer-portal/connector-info.md) |

Last updated 3 minutes ago

Was this helpful?