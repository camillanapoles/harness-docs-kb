---
title: "get-catalog-custom-properties-for-given-entity"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/get-catalog-custom-properties-for-given-entity.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get catalog custom properties for given entity

get

Authorizations

Query parameters

entity\_ref string Required

Identifier for catalog entity

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/catalog/custom-properties/entity

```
GET /v1/catalog/custom-properties/entity?entity_ref=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "properties": [
  {
   "property": "text",
   "value": {},
   "mode": "append"
  }
 ]
}
```
| [Previous Delete catalog custom properties](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/delete-catalog-custom-properties.md) | [Next Ingest catalog custom properties for given entity](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/ingest-catalog-custom-properties-for-given-entity.md) |

Last updated 3 minutes ago

Was this helpful?