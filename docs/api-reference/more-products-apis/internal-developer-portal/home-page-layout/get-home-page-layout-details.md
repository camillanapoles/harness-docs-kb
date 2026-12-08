---
title: "get-home-page-layout-details"
path: /api-reference/more-products-apis/internal-developer-portal/home-page-layout/get-home-page-layout-details.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/home-page-layout

```
GET /v1/home-page-layout HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "home_page_layout": {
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
  "cards": [
   {
    "default_card": true,
    "type": "LEARN_MORE",
    "title": "text",
    "draft": true,
    "identifier": "text",
    "icon_url": "text"
   }
  ]
 }
}
```
| [Previous Delete homepage layout icon](../../../../api-reference/more-products-apis/internal-developer-portal/home-page-layout/delete-homepage-layout-icon.md) | [Next Save Home Page Layout Details](../../../../api-reference/more-products-apis/internal-developer-portal/home-page-layout/save-home-page-layout-details.md) |

Last updated 2 minutes ago

Was this helpful?