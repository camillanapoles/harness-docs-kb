---
title: "get-connector-info"
path: /api-reference/more-products-apis/internal-developer-portal/connector-info/get-connector-info.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Connector Info

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/connector-info

```
GET /v1/connector-info HTTP/1.1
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
| [Previous Connector Info](../../../../api-reference/more-products-apis/internal-developer-portal/connector-info.md) | [Next Create or Update Connector Info](../../../../api-reference/more-products-apis/internal-developer-portal/connector-info/create-or-update-connector-info.md) |

Last updated 3 minutes ago

Was this helpful?