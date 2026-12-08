---
title: "get-yaml-for-home-page-layout"
path: /api-reference/more-products-apis/internal-developer-portal/home-page-layout/get-yaml-for-home-page-layout.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

yaml string Required

get/v1/home-page-layout/yaml

```
GET /v1/home-page-layout/yaml HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "yaml": "text"
}
```
| [Previous Save Home Page Layout Details](../../../../api-reference/more-products-apis/internal-developer-portal/home-page-layout/save-home-page-layout-details.md) | [Next Card](../../../../api-reference/more-products-apis/internal-developer-portal/card.md) |

Last updated 2 minutes ago

Was this helpful?