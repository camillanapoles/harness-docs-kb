---
title: "create-or-update-connector-info"
path: /api-reference/more-products-apis/internal-developer-portal/connector-info/create-or-update-connector-info.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Create or update connector info

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

201

Example response

application/json

post/v1/connector-info

```
POST /v1/connector-info HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 76

```
{
"connector_details": {
"identifier": "text",
"type": "Github",
"message": "text"
}
}
```
| [Previous Get Connector Info](../../../../api-reference/more-products-apis/internal-developer-portal/connector-info/get-connector-info.md) | [Next Get Connector Info by Provider Type](../../../../api-reference/more-products-apis/internal-developer-portal/connector-info/get-connector-info-by-provider-type.md) |

Last updated 2 minutes ago

Was this helpful?