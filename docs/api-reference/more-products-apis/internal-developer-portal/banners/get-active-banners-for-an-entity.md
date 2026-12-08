---
title: "get-active-banners-for-an-entity"
path: /api-reference/more-products-apis/internal-developer-portal/banners/get-active-banners-for-an-entity.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get active banners targeting the given entity, ordered by intent priority then creation time. Banners list is capped at 5; total\_active reports the full count so callers can render overflow indicators.

get

Authorizations

Query parameters

entity\_ref string Required

Identifier for catalog entity

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Active banners for an entity with total count

application/json

Active banners for an entity, capped at 5, with total count for overflow display.

total\_active integer · int32 Required

Total number of currently-active banners targeting this entity \(across all intents\). Values above the returned list length indicate overflow \(e.g. UI can render "\+N more"\).

get/v1/active-entity-banners

```
GET /v1/active-entity-banners?entity_ref=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "banners": [
  {
   "identifier": "text",
   "name": "text",
   "title": "text",
   "message": "text",
   "intent": "INFORMATIONAL",
   "enabled": true,
   "call_to_action": {
    "label": "text",
    "url": "text"
   },
   "target_entity_refs": [
    "text"
   ],
   "start_time": 1,
   "end_time": 1,
   "cron_expression": "text",
   "duration_minutes": 1,
   "timezone": "text",
   "created_at": 1,
   "last_modified_at": 1
  }
 ],
 "total_active": 1
}
```
| [Previous Delete a banner](../../../../api-reference/more-products-apis/internal-developer-portal/banners/delete-a-banner.md) | [Next Catalog Custom Properties](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-custom-properties.md) |

Last updated 3 minutes ago

Was this helpful?