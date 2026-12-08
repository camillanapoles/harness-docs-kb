---
title: "update-a-global-data-source-location"
path: /api-reference/more-products-apis/internal-developer-portal/data-source/update-a-global-data-source-location.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update a Harness-managed global HQL or Catalog data source location.

put

Authorizations

Path parameters

data-source string Required

Identifier for datasource

data-source-location-id string Required

Data source location identifier

Body

Responses

200

Default response for Save/Edit operations

application/json

status string Required

put/v1/data-sources/\{data-source\}/data-source-locations/\{data-source-location-id\}

```
PUT /v1/data-sources/{data-source}/data-source-locations/{data-source-location-id} HTTP/1.1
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
| [Previous Update a global data point](../../../../api-reference/more-products-apis/internal-developer-portal/data-source/update-a-global-data-point.md) | [Next Entities](../../../../api-reference/more-products-apis/internal-developer-portal/entities.md) |

Last updated 2 minutes ago

Was this helpful?