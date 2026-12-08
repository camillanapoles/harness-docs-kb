---
title: "ingest-plugin-layout"
path: /api-reference/more-products-apis/internal-developer-portal/layout-proxy/ingest-plugin-layout.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Ingest plugin layout

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

operation\_type string Required

Responses

200

Layout response

text/plain

object · LayoutResponse Optional

post/v1/layout/ingest

```
POST /v1/layout/ingest HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 225

{
 "operation_type": "text",
 "exports": {
  "pages": 1,
  "tab_contents": 1,
  "cards": 1,
  "default_entity_types": [
   "text"
  ],
  "export_details": [
   {
    "type": "text",
    "name": "text",
    "add_by_default": true,
    "default_route": "text",
    "layout_schema_specs": {}
   }
  ]
 }
}
```
```
{}
```
| [Previous Get Layout Health](../../../../api-reference/more-products-apis/internal-developer-portal/layout-proxy/get-layout-health.md) | [Next Layout Proxy V2](../../../../api-reference/more-products-apis/internal-developer-portal/layout-proxy-v2.md) |

Last updated 2 minutes ago

Was this helpful?