---
title: "save-a-catalog-view"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-views/save-a-catalog-view.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Saves a view for the calling user. A user can keep at most 10 views per account. Filter names are team, name, entity\_type, lifecycle, tags, integration\_type, last\_updated\_after and last\_updated\_before; each carries a list of values, and last\_updated\_after and last\_updated\_before take exactly one value, an epoch millisecond timestamp \(entities updated strictly after, or strictly before, it\).

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

viewName string Required

Responses

201

The saved view.

application/json

viewId string Optional

viewName string Optional

total integer · int64 Optional

Number of entities matching the filters; left out when it could not be counted.

400

The view is invalid, the caller has no user, or the caller already has 10 views.

post/v1/catalog/view

```
POST /v1/catalog/view HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 90

{
 "viewName": "text",
 "filters": {
  "empty": true,
  "ANY_ADDITIONAL_PROPERTY": {
   "values": [
    "text"
   ]
  }
 }
}
```
```
{
 "viewId": "text",
 "viewName": "text",
 "filters": {
  "empty": true,
  "ANY_ADDITIONAL_PROPERTY": {
   "values": [
    "text"
   ]
  }
 },
 "total": 1
}
```
| [Previous Catalog Views](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-views.md) | [Next Update a catalog view](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-views/update-a-catalog-view.md) |

Last updated 3 minutes ago

Was this helpful?