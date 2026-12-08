---
title: "update-a-global-data-point"
path: /api-reference/more-products-apis/internal-developer-portal/data-source/update-a-global-data-point.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update metadata for a Harness-managed global data point.

put

Authorizations

Path parameters

data-source string Required

Identifier for datasource

data-point-id string Required

Data point identifier

Body

Responses

200

Default response for Save/Edit operations

application/json

status string Required

put/v1/data-sources/\{data-source\}/datapoints/\{data-point-id\}

```
PUT /v1/data-sources/{data-source}/datapoints/{data-point-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 331

{
 "data_point_details": {
  "identifier": "text",
  "name": "text",
  "type": "NUMBER",
  "description": "text",
  "detailed_description": "text",
  "input_details": [
   {
    "key": "text",
    "description": "text",
    "required": true
   }
  ],
  "data_source_location_identifier": "text",
  "outcome_expression": "text",
  "is_conditional": true,
  "conditional_input_value_description": "text"
 }
}
```
```
{
 "status": "text"
}
```
| [Previous Get Data Sources and Data Points Map for Account](../../../../api-reference/more-products-apis/internal-developer-portal/data-source/get-data-sources-and-data-points-map-for-account.md) | [Next Update a global data source location](../../../../api-reference/more-products-apis/internal-developer-portal/data-source/update-a-global-data-source-location.md) |

Last updated 2 minutes ago

Was this helpful?