---
title: "get-data-sources-and-data-points-map-for-account"
path: /api-reference/more-products-apis/internal-developer-portal/data-source/get-data-sources-and-data-points-map-for-account.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

API for getting the map of data sources and data points for account

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for getting the data source and data point map

application/json

Response for getting the data sources and data points map

get/v1/data-sources/data-points/map

```
GET /v1/data-sources/data-points/map HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "data_source_data_points_map": [
  {
   "data_source": {
    "identifier": "text",
    "name": "text",
    "description": "text"
   },
   "data_points": [
    {
     "type": "text",
     "name": "text",
     "description": "text",
     "data_point_identifier": "text",
     "detailed_description": "text",
     "input_details": [
      {
       "key": "text",
       "description": "text",
       "required": true
      }
     ]
    }
   ]
  }
 ]
}
```
| [Previous Get Datasources Present In Account](../../../../api-reference/more-products-apis/internal-developer-portal/data-source/get-datasources-present-in-account.md) | [Next Update a global data point](../../../../api-reference/more-products-apis/internal-developer-portal/data-source/update-a-global-data-point.md) |

Last updated 2 minutes ago

Was this helpful?