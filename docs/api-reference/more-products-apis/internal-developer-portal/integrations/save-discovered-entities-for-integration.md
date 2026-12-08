---
title: "save-discovered-entities-for-integration"
path: /api-reference/more-products-apis/internal-developer-portal/integrations/save-discovered-entities-for-integration.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Save discovered entities for integration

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

all boolean Optional

selection\_filter string · enum Optional Possible values:

auto\_discover boolean Optional

Responses

202

Save discovered entities for integration request accepted for processing

```
No content
```
post/v1/integrations/\{integration-id\}/discover/entities

```
POST /v1/integrations/{integration-id}/discover/entities HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 205

{
 "all": true,
 "selection_filter": "ALL",
 "integration_entities": [
  {
   "integration_entity_id": "text",
   "action": "REGISTER",
   "action_destination": "text",
   "action_identifier": "text",
   "type": "text"
  }
 ],
 "auto_discover": true
}
```
| [Previous Get discovered entities for integration](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/get-discovered-entities-for-integration.md) | [Next Get imported entities for integration](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/get-imported-entities-for-integration.md) |

Last updated 3 minutes ago

Was this helpful?