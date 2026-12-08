---
title: "create-a-global-data-point"
path: /api-reference/more-products-apis/internal-developer-portal/data-source/create-a-global-data-point.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Create a Harness-managed global data point using an existing data source and data source location.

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

post/v1/data-sources/\{data-source\}/datapoints

```
POST /v1/data-sources/{data-source}/datapoints HTTP/1.1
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
| [Previous Get DataPoints present in DataSources for an account](../../../../api-reference/more-products-apis/internal-developer-portal/data-source/get-datapoints-present-in-datasources-for-an-account.md) | [Next Create a global data source location](../../../../api-reference/more-products-apis/internal-developer-portal/data-source/create-a-global-data-source-location.md) |

Last updated 2 minutes ago

Was this helpful?