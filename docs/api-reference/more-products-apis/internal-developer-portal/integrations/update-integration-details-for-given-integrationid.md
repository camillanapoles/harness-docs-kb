---
title: "update-integration-details-for-given-integrationid"
path: /api-reference/more-products-apis/internal-developer-portal/integrations/update-integration-details-for-given-integrationid.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update integration details for given integrationId

put

Authorizations

Path parameters

integration string Required

Integration

integration-id string Required

Integration Identifier

Query parameters

dry\_run boolean Optional

This is used if we need to dry run for integration

Default: `false`

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Abstract for integration request

Responses

200

Response for integration

application/json

put/v1/integrations/\{integration\}/\{integration-id\}

```
PUT /v1/integrations/{integration}/{integration-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 26

{
 "request": {
  "type": "git"
 }
}
```
```
{
 "response": {
  "type": "git"
 }
}
```
| [Previous Get integration details for given integrationId](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/get-integration-details-for-given-integrationid.md) | [Next Unlink entities for integration](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/unlink-entities-for-integration.md) |

Last updated 3 minutes ago

Was this helpful?