---
title: "toggle-catalog-custom-properties"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/toggle-catalog-custom-properties.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Authorizations

Query parameters

enabled boolean Required

flag for checking enablement/disablement

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

No Content

application/json

object Optional

post/v1/catalog/custom-properties/toggle

```
POST /v1/catalog/custom-properties/toggle?enabled=true HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{}
```
| [Previous Delete entities for given custom property](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/delete-entities-for-given-custom-property.md) | [Next Catalog Entities](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-entities.md) |

Last updated 3 minutes ago

Was this helpful?