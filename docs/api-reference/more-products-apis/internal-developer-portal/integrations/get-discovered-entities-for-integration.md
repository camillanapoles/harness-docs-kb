---
title: "get-discovered-entities-for-integration"
path: /api-reference/more-products-apis/internal-developer-portal/integrations/get-discovered-entities-for-integration.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get discovered entities for integration

get

Authorizations

Path parameters

integration-id string Required

Integration Identifier

Query parameters

org\_id string Optional

Identifier field of the organisation the resource is scoped to

project\_id string Optional

Identifier field of the project the resource is scoped to

page integer · int32 Optional

Pagination page number for non-HarnessCI integrations. Ignored for HarnessCI integrations.

limit integer · int32 Optional

Pagination: Number of items to return

sort string Optional

Parameter on the basis of which sorting is done.

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

kinds string Optional

Comma-separated list of raw entity kinds to filter by \(e.g. services,environments\)

filters string\[\]Optional

Field filters in field\_name:value format. Repeat the parameter to provide multiple values or fields \(for example, filters=org:acme&filters=org:harness\). Values for the same field use OR semantics; different fields use AND semantics.

include\_fields string Optional

Comma-separated field names to copy onto each entity \(for example, org,isPrivate\). Each name is resolved only through the integration config field mappings for the entity kind. The include name must equal source\_field exactly; spec.org does not match org. There is no fallback to integration properties. A missing mapping or missing target path is returned as null. Values appear on the entity as fields. Use include\_paths to read a raw data path such as metadata.integration\_properties.GitHub.org.

include\_paths string Optional

Comma-separated paths read verbatim from the mapped entity data \(for example, metadata.integration\_properties.GitHub.org\). org means data.org. The response key is the path string as requested. Values appear on the entity as paths, never mixed into fields. Omitted when include\_paths is not provided.

prev\_offset integer · int32 Optional

Raw source boundary for backward navigation. Used only for HarnessCI integrations.

next\_offset integer · int32 Optional

Raw source boundary for forward navigation. Used only for HarnessCI integrations.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for discovered entities

application/json

Raw source boundary for backward navigation. Returned only for HarnessCI integrations.

Raw source boundary for forward navigation. Returned only for HarnessCI integrations.

get/v1/integrations/\{integration-id\}/discover/entities

```
GET /v1/integrations/{integration-id}/discover/entities HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "entities": [
  {
   "integration_entity_id": "text",
   "kind": "text",
   "scope": "text",
   "identifier": "text",
   "type": "text",
   "name": "text",
   "fields": {
    "ANY_ADDITIONAL_PROPERTY": {}
   },
   "paths": {
    "ANY_ADDITIONAL_PROPERTY": {}
   },
   "action_destination": {
    "default_action": "REGISTER",
    "register": {
     "name": "text"
    },
    "merge": [
     {
      "entity_ref": "text",
      "name": "text"
     }
    ],
    "merge_suggestions": [
     {
      "entity_ref": "text",
      "name": "text"
     }
    ]
   },
   "discovered_at": 1
  }
 ],
 "merge_suggestions": [
  {
   "entity_ref": "text",
   "name": "text"
  }
 ],
 "prev_offset": 1,
 "next_offset": 1
}
```
| [Previous Delete integrations](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/delete-integrations.md) | [Next Save discovered entities for integration](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/save-discovered-entities-for-integration.md) |

Last updated 3 minutes ago

Was this helpful?