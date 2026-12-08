---
title: "list-all-persona-views"
path: /api-reference/more-products-apis/internal-developer-portal/persona-views/list-all-persona-views.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Authorizations

Query parameters

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 Optional

Pagination: Number of items to return

sort string Optional

Parameter on the basis of which sorting is done.

order string Optional

Order on the basis of which sorting is done.

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Paginated list of persona views

application/json

403

Forbidden

get/v1/persona-views

```
GET /v1/persona-views HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "views": [
  {
   "identifier": "text",
   "name": "text",
   "description": "text",
   "ootb": true,
   "cards": [
    {
     "default_card": true,
     "type": "LEARN_MORE",
     "title": "text",
     "draft": true,
     "identifier": "text",
     "icon_url": "text"
    }
   ],
   "user_group_refs": [
    {
     "identifier": "text",
     "name": "text"
    }
   ],
   "header": {
    "header_text": "text",
    "quick_links": [
     {
      "icon": "text",
      "title": "text",
      "url": "text",
      "identifier": "text"
     }
    ]
   },
   "banner": {
    "image": {
     "url": "text",
     "uploads": [
      "text"
     ],
     "selected": "text"
    },
    "video": {
     "url": "text",
     "uploads": [
      "text"
     ],
     "selected": "text"
    },
    "type": "text",
    "banner_enabled": true,
    "image_full_width": true
   },
   "created_at": 1,
   "last_updated_at": 1
  }
 ]
}
```
| [Previous Get persona views for current user](../../../../api-reference/more-products-apis/internal-developer-portal/persona-views/get-persona-views-for-current-user.md) | [Next Provision](../../../../api-reference/more-products-apis/internal-developer-portal/provision.md) |

Last updated 3 minutes ago

Was this helpful?