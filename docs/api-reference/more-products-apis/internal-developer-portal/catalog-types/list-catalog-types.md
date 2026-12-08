---
title: "list-catalog-types"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-types/list-catalog-types.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lists every UDP entity type of the account that is annotated with both catalog and glossary. The response is keyed by the short type name \(the type id without its provider prefix\). total and icon are populated when known.

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Catalog types keyed by short type name.

application/json

Catalog types keyed by full entity type id \(e.g. glossary:service\).

empty boolean Optional

403

The caller lacks the idp\_catalog\_view permission.

502

The UDP schema service is unavailable or not configured.

get/v1/catalog-types

```
GET /v1/catalog-types HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "empty": true,
 "ANY_ADDITIONAL_PROPERTY": {
  "name": "text",
  "total": 1,
  "icon": "text"
 }
}
```
| [Previous Catalog Types](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-types.md) | [Next Catalog Views](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-views.md) |

Last updated 3 minutes ago

Was this helpful?