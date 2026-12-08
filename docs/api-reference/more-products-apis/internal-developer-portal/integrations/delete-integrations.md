---
title: "delete-integrations"
path: /api-reference/more-products-apis/internal-developer-portal/integrations/delete-integrations.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Delete integrations

delete

Authorizations

Path parameters

integration string Required

Integration

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/integrations/\{integration\}

```
DELETE /v1/integrations/{integration} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Create integration](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/create-integration.md) | [Next Get discovered entities for integration](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/get-discovered-entities-for-integration.md) |

Last updated 3 minutes ago

Was this helpful?