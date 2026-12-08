---
title: "delete-layout-v3"
path: /api-reference/more-products-apis/internal-developer-portal/layouts-v3/delete-layout-v3.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Delete layout V3.

delete

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

LayoutRequest

name string Optional

id string Optional

yaml string Optional

display\_name string Optional

default\_yaml string Optional

type string Optional

description string Optional

entity\_kind string Optional

entity\_type string Optional

harness\_managed boolean Optional

Responses

200

Layout response

text/plain

object · LayoutResponse Optional

delete/v3/layout

```
DELETE /v3/layout HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 301

{
 "name": "text",
 "id": "text",
 "yaml": "text",
 "display_name": "text",
 "default_yaml": "text",
 "type": "text",
 "description": "text",
 "entity_kind": "text",
 "entity_type": "text",
 "created_by": {
  "uuid": "text",
  "name": "text",
  "email": "text"
 },
 "updated_by": {
  "uuid": "text",
  "name": "text",
  "email": "text"
 },
 "harness_managed": true
}
```
```
{}
```
| [Previous Create layout V3](../../../../api-reference/more-products-apis/internal-developer-portal/layouts-v3/create-layout-v3.md) | [Next Get Layout Health V3](../../../../api-reference/more-products-apis/internal-developer-portal/layouts-v3/get-layout-health-v3.md) |

Last updated 2 minutes ago

Was this helpful?