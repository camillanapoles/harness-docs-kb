---
title: "delete-a-persona-view"
path: /api-reference/more-products-apis/internal-developer-portal/persona-views/delete-a-persona-view.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

delete

Authorizations

Path parameters

persona-view-identifier string Required

Persona View Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
403

Forbidden

404

Not Found

delete/v1/persona-views/\{persona-view-identifier\}

```
DELETE /v1/persona-views/{persona-view-identifier} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Create or update a persona view](../../../../api-reference/more-products-apis/internal-developer-portal/persona-views/create-or-update-a-persona-view.md) | [Next Get data for the Comparison by Hierarchy card](../../../../api-reference/more-products-apis/internal-developer-portal/persona-views/get-data-for-the-comparison-by-hierarchy-card.md) |

Last updated 3 minutes ago

Was this helpful?