---
title: "get-persona-views-for-current-user"
path: /api-reference/more-products-apis/internal-developer-portal/persona-views/get-persona-views-for-current-user.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Persona views for the authenticated user

application/json

403

Forbidden

get/v1/persona-views/me

```
GET /v1/persona-views/me HTTP/1.1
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
| [Previous Get data for the Comparison by Hierarchy card](../../../../api-reference/more-products-apis/internal-developer-portal/persona-views/get-data-for-the-comparison-by-hierarchy-card.md) | [Next List all persona views](../../../../api-reference/more-products-apis/internal-developer-portal/persona-views/list-all-persona-views.md) |

Last updated 3 minutes ago

Was this helpful?