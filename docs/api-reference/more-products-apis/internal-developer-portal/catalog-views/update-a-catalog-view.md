---
title: "update-a-catalog-view"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-views/update-a-catalog-view.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Replaces the name and filters of a view of the calling user.

put

Authorizations

Query parameters

viewId string Required

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

viewName string Required

Responses

200

The updated view.

application/json

viewId string Optional

viewName string Optional

total integer · int64 Optional

Number of entities matching the filters; left out when it could not be counted.

400

The view is invalid or the caller has no user.

404

The caller has no such view.

put/v1/catalog/view

```
PUT /v1/catalog/view?viewId=text HTTP/1.1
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
| [Previous Save a catalog view](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-views/save-a-catalog-view.md) | [Next Delete a catalog view](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-views/delete-a-catalog-view.md) |

Last updated 3 minutes ago

Was this helpful?