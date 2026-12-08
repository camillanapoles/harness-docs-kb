---
title: "unlink-entities-for-integration"
path: /api-reference/more-products-apis/internal-developer-portal/integrations/unlink-entities-for-integration.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Unlink entities for integration

post

Authorizations

Path parameters

integration-id string Required

Integration Identifier

Query parameters

org\_id string Optional

Identifier field of the organisation the resource is scoped to

project\_id string Optional

Identifier field of the project the resource is scoped to

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

entity\_refs string\[\]Required

Responses

200

Response for unlink integration entities

application/json

post/v1/integrations/\{integration-id\}/entities/unlink

```
POST /v1/integrations/{integration-id}/entities/unlink HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 24

{
 "entity_refs": [
  "text"
 ]
}
```
```
[
 {
  "success": [
   {
    "entity_ref": "text",
    "name": "text"
   }
  ],
  "failed": [
   {
    "entity_ref": "text",
    "name": "text"
   }
  ]
 }
]
```
| [Previous Update integration details for given integrationId](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/update-integration-details-for-given-integrationid.md) | [Next Kinds](../../../../api-reference/more-products-apis/internal-developer-portal/kinds.md) |

Last updated 3 minutes ago

Was this helpful?