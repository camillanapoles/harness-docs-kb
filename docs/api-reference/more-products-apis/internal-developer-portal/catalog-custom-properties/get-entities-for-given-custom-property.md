---
title: "get-entities-for-given-custom-property"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/get-entities-for-given-custom-property.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get entities for given custom property

get

Authorizations

Query parameters

property string Required

Identifier for catalog property

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

mode string Optional

get/v1/catalog/custom-properties/property

```
GET /v1/catalog/custom-properties/property?property=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "entity_refs": [
  {
   "entity_ref": "text",
   "value": {}
  }
 ],
 "mode": "text"
}
```
| [Previous Delete catalog custom properties for given entity](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/delete-catalog-custom-properties-for-given-entity.md) | [Next Ingest entities for given custom property](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/ingest-entities-for-given-custom-property.md) |

Last updated 3 minutes ago

Was this helpful?