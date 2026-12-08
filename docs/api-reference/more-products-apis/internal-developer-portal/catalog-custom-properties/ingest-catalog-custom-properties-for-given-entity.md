---
title: "ingest-catalog-custom-properties-for-given-entity"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/ingest-catalog-custom-properties-for-given-entity.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Ingest catalog custom properties for given entity

post

Authorizations

Query parameters

dry\_run boolean Optional

Dry run catalog custom properties

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

entity\_ref string Optional

property string Optional

value object Optional

mode string · enum Optional Possible values:

Responses

200

Example response

application/json

status string · enum Required Possible values:

message string Required

post/v1/catalog/custom-properties/entity

```
POST /v1/catalog/custom-properties/entity HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 128

{
 "entity_ref": "text",
 "property": "text",
 "value": {},
 "mode": "append",
 "properties": [
  {
   "property": "text",
   "value": {},
   "mode": "append"
  }
 ]
}
```
```
{
 "status": "SUCCESS",
 "message": "text"
}
```
| [Previous Get catalog custom properties for given entity](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/get-catalog-custom-properties-for-given-entity.md) | [Next Delete catalog custom properties for given entity](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/delete-catalog-custom-properties-for-given-entity.md) |

Last updated 3 minutes ago

Was this helpful?