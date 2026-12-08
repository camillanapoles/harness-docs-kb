---
title: "ingest-catalog-custom-properties"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/ingest-catalog-custom-properties.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Ingest catalog custom properties

post

Authorizations

Query parameters

dry\_run boolean Optional

Dry run catalog custom properties

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Custom Property filter request for ingestion

property string Required

value object Required

mode string · enum Optional Possible values:

skip\_entity\_refs string\[\]Optional

Responses

200

Example response

application/json

post/v1/catalog/custom-properties

```
POST /v1/catalog/custom-properties HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 186

{
 "property": "text",
 "value": {},
 "mode": "append",
 "filter": {
  "kind": "text",
  "type": "text",
  "owners": [
   "text"
  ],
  "tags": [
   "text"
  ],
  "lifecycle": [
   "text"
  ],
  "scopes": [
   "text"
  ]
 },
 "skip_entity_refs": [
  "text"
 ]
}
```
```
{
 "property": "text",
 "entities_with_additions": {
  "count": 1,
  "entity_refs": [
   "text"
  ]
 },
 "entities_with_updates": {
  "count": 1,
  "entity_refs": [
   "text"
  ]
 }
}
```
| [Previous Catalog Custom Properties](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties.md) | [Next Delete catalog custom properties](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties/delete-catalog-custom-properties.md) |

Last updated 3 minutes ago

Was this helpful?