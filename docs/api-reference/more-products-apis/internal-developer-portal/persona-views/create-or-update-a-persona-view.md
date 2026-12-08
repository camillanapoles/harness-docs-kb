---
title: "create-or-update-a-persona-view"
path: /api-reference/more-products-apis/internal-developer-portal/persona-views/create-or-update-a-persona-view.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

put

Authorizations

Path parameters

persona-view-identifier string Required

Persona View Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Persona view response

application/json

400

Bad Request

403

Forbidden

put/v1/persona-views/\{persona-view-identifier\}

```
PUT /v1/persona-views/{persona-view-identifier} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 508

{
 "persona_view": {
  "name": "text",
  "description": "text",
  "user_group_identifiers": [
   "text"
  ],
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
  }
 }
}
```
```
{
 "persona_view": {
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
}
```
| [Previous Get a persona view](../../../../api-reference/more-products-apis/internal-developer-portal/persona-views/get-a-persona-view.md) | [Next Delete a persona view](../../../../api-reference/more-products-apis/internal-developer-portal/persona-views/delete-a-persona-view.md) |

Last updated 2 minutes ago

Was this helpful?