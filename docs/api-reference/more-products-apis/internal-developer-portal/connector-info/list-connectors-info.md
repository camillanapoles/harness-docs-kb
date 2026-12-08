---
title: "list-connectors-info"
path: /api-reference/more-products-apis/internal-developer-portal/connector-info/list-connectors-info.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get all connectors info

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/connectors-info

```
GET /v1/connectors-info HTTP/1.1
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
| [Previous Get Connector Info by Provider Type](../../../../api-reference/more-products-apis/internal-developer-portal/connector-info/get-connector-info-by-provider-type.md) | [Next Data Source](../../../../api-reference/more-products-apis/internal-developer-portal/data-source.md) |

Last updated 2 minutes ago

Was this helpful?