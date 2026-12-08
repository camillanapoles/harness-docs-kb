---
title: "delete-custom-link-card-quick-links-icon"
path: /api-reference/more-products-apis/internal-developer-portal/home-page-layout/delete-custom-link-card-quick-links-icon.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

delete

Path parameters

card-identifier string Required

quick-link-identifier string Required

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/home-page-layout/custom-card/\{card-identifier\}/quick-links/\{quick-link-identifier\}/icon

```
DELETE /v1/home-page-layout/custom-card/{card-identifier}/quick-links/{quick-link-identifier}/icon HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Home Page Layout](../../../../api-reference/more-products-apis/internal-developer-portal/home-page-layout.md) | [Next Delete header quick links icon](../../../../api-reference/more-products-apis/internal-developer-portal/home-page-layout/delete-header-quick-links-icon.md) |

Last updated 2 minutes ago

Was this helpful?