---
title: "get-integration-details-for-given-integrationid"
path: /api-reference/more-products-apis/internal-developer-portal/integrations/get-integration-details-for-given-integrationid.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get integration details for given integrationId

get

Authorizations

Path parameters

integration string Required

Integration

integration-id string Required

Integration Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for integration

application/json

get/v1/integrations/\{integration\}/\{integration-id\}

```
GET /v1/integrations/{integration}/{integration-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "response": {
  "type": "git"
 }
}
```
| [Previous Get imported entities for integration](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/get-imported-entities-for-integration.md) | [Next Update integration details for given integrationId](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/update-integration-details-for-given-integrationid.md) |

Last updated 3 minutes ago

Was this helpful?