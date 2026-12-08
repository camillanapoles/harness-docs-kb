---
title: "deletes-multiple-backstage-env-variables"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/deletes-multiple-backstage-env-variables.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Deletes the multiple backstage env variables specified in the request

delete

Authorizations

Query parameters

backstage-env-variable string\[\]Optional

Identifier field of backstage env variable

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/backstage-env-variables/batch

```
DELETE /v1/backstage-env-variables/batch HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Updates Multiple backstage env variables](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/updates-multiple-backstage-env-variables.md) | [Next Get Backstage Environment Variable](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/get-backstage-environment-variable.md) |

Last updated 2 minutes ago

Was this helpful?