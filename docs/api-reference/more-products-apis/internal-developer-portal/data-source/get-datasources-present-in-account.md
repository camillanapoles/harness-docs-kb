---
title: "get-datasources-present-in-account"
path: /api-reference/more-products-apis/internal-developer-portal/data-source/get-datasources-present-in-account.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

API for getting all the datasources present in account.

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response containing list of data sources present in account

application/json

Response for list of data sources

get/v1/data-sources

```
GET /v1/data-sources HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "data_sources": [
  {
   "identifier": "text",
   "name": "text",
   "description": "text"
  }
 ]
}
```
| [Previous Create a global data source location](../../../../api-reference/more-products-apis/internal-developer-portal/data-source/create-a-global-data-source-location.md) | [Next Get Data Sources and Data Points Map for Account](../../../../api-reference/more-products-apis/internal-developer-portal/data-source/get-data-sources-and-data-points-map-for-account.md) |

Last updated 2 minutes ago

Was this helpful?