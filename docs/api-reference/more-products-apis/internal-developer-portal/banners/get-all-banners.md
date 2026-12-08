---
title: "get-all-banners"
path: /api-reference/more-products-apis/internal-developer-portal/banners/get-all-banners.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

List banners

get

Authorizations

Query parameters

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 Optional

Pagination: Number of items to return

sort string Optional

Parameter on the basis of which sorting is done.

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for all banners available

application/json

get/v1/entity-banners

```
GET /v1/entity-banners HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 {
  "banner": {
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
 }
]
```
| [Previous Banners](../../../../api-reference/more-products-apis/internal-developer-portal/banners.md) | [Next Create a banner](../../../../api-reference/more-products-apis/internal-developer-portal/banners/create-a-banner.md) |

Last updated 3 minutes ago

Was this helpful?