---
title: "get-datapoints-present-in-datasources-for-an-account"
path: /api-reference/more-products-apis/internal-developer-portal/data-source/get-datapoints-present-in-datasources-for-an-account.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get DataPoints Present in DataSources

get

Authorizations

Path parameters

data-source string Required

Identifier for datasource

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

Resposne for List of Data Points

get/v1/data-sources/\{data-source\}/datapoints

```
GET /v1/data-sources/{data-source}/datapoints HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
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
```
| [Previous Data Source](../../../../api-reference/more-products-apis/internal-developer-portal/data-source.md) | [Next Create a global data point](../../../../api-reference/more-products-apis/internal-developer-portal/data-source/create-a-global-data-point.md) |

Last updated 2 minutes ago

Was this helpful?