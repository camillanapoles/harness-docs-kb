---
title: "list-the-saved-catalog-views-of-the-caller"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-views/list-the-saved-catalog-views-of-the-caller.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lists the views the calling user saved in the account, oldest first. A view is a saved set of catalog filters and belongs to one user within one account. total is the number of entities matching the view's filters; it is left out when the count failed, or when a filter of the view cannot be applied to a count yet \(team, integration\_type, or more than one name\).

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

The views of the caller.

application/json

viewId string Optional

viewName string Optional

total integer · int64 Optional

Number of entities matching the filters; left out when it could not be counted.

400

The request carries no user.

get/v1/catalog/view/all

```
GET /v1/catalog/view/all HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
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
]
```
| [Previous Delete a catalog view](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-views/delete-a-catalog-view.md) | [Next Checks](../../../../api-reference/more-products-apis/internal-developer-portal/checks.md) |

Last updated 3 minutes ago

Was this helpful?