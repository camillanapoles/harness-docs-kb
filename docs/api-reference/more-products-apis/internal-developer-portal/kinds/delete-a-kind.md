---
title: "delete-a-kind"
path: /api-reference/more-products-apis/internal-developer-portal/kinds/delete-a-kind.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Delete a Kind.

delete

Authorizations

Path parameters

identifier string Required

Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/kinds/\{identifier\}

```
DELETE /v1/kinds/{identifier} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update a Kind](../../../../api-reference/more-products-apis/internal-developer-portal/kinds/update-a-kind.md) | [Next Get Kind Schema](../../../../api-reference/more-products-apis/internal-developer-portal/kinds/get-kind-schema.md) |

Last updated 3 minutes ago

Was this helpful?