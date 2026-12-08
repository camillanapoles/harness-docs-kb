---
title: "create-a-global-data-source-location"
path: /api-reference/more-products-apis/internal-developer-portal/data-source/create-a-global-data-source-location.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Create a Harness-managed global HQL or Catalog data source location for a data source.

post

Authorizations

Path parameters

data-source string Required

Identifier for datasource

Body

Responses

201

Default response for Save/Edit operations

application/json

status string Required

post/v1/data-sources/\{data-source\}/data-source-locations

```
POST /v1/data-sources/{data-source}/data-source-locations HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 103

{
 "data_source_location_details": {
  "identifier": "text",
  "type": "HQL",
  "hql_template": "text",
  "jexl": "text"
 }
}
```
```
{
 "status": "text"
}
```
| [Previous Create a global data point](../../../../api-reference/more-products-apis/internal-developer-portal/data-source/create-a-global-data-point.md) | [Next Get Datasources Present In Account](../../../../api-reference/more-products-apis/internal-developer-portal/data-source/get-datasources-present-in-account.md) |

Last updated 2 minutes ago

Was this helpful?