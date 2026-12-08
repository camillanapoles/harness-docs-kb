---
title: "delete-homepage-layout-icon"
path: /api-reference/more-products-apis/internal-developer-portal/home-page-layout/delete-homepage-layout-icon.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

delete

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

icon\_url string Required

Responses

204

```
No content
```
delete/v1/home-page-layout/icon

```
DELETE /v1/home-page-layout/icon HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 19

{
 "icon_url": "text"
}
```
| [Previous Delete card icon](../../../../api-reference/more-products-apis/internal-developer-portal/home-page-layout/delete-card-icon.md) | [Next Get Home Page Layout Details](../../../../api-reference/more-products-apis/internal-developer-portal/home-page-layout/get-home-page-layout-details.md) |

Last updated 2 minutes ago

Was this helpful?