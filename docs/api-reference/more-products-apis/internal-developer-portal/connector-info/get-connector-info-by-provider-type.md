---
title: "get-connector-info-by-provider-type"
path: /api-reference/more-products-apis/internal-developer-portal/connector-info/get-connector-info-by-provider-type.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get connector info by connector provider type

get

Authorizations

Path parameters

provider-type string Required

Provider Type

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/connector-info/\{provider-type\}

```
GET /v1/connector-info/{provider-type} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "connector_details": {
  "identifier": "text",
  "type": "Github",
  "message": "text"
 }
}
```
| [Previous Create or Update Connector Info](../../../../api-reference/more-products-apis/internal-developer-portal/connector-info/create-or-update-connector-info.md) | [Next List Connectors Info](../../../../api-reference/more-products-apis/internal-developer-portal/connector-info/list-connectors-info.md) |

Last updated 2 minutes ago

Was this helpful?