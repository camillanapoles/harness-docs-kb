---
title: "delete-a-banner"
path: /api-reference/more-products-apis/internal-developer-portal/banners/delete-a-banner.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Delete a banner

delete

Authorizations

Path parameters

banner-id string Required

Banner Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/entity-banners/\{banner-id\}

```
DELETE /v1/entity-banners/{banner-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update a banner](../../../../api-reference/more-products-apis/internal-developer-portal/banners/update-a-banner.md) | [Next Get active banners for an entity](../../../../api-reference/more-products-apis/internal-developer-portal/banners/get-active-banners-for-an-entity.md) |

Last updated 3 minutes ago

Was this helpful?