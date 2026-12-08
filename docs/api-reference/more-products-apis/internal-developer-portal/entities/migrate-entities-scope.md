---
title: "migrate-entities-scope"
path: /api-reference/more-products-apis/internal-developer-portal/entities/migrate-entities-scope.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Request body for Entities migrate

entity\_refs string\[\]Optional

destination\_scope string Required

Responses

200

Default response for Save/Edit operations

application/json

status string Required

post/v1/entities/migrate

```
POST /v1/entities/migrate HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 163

{
 "entity_refs": [
  "text"
 ],
 "filter": {
  "kind": "text",
  "type": "text",
  "owners": [
   "text"
  ],
  "tags": [
   "text"
  ],
  "lifecycle": [
   "text"
  ],
  "scopes": [
   "text"
  ]
 },
 "destination_scope": "text"
}
```
```
{
 "status": "text"
}
```
| [Previous Import an Entity](../../../../api-reference/more-products-apis/internal-developer-portal/entities/import-an-entity.md) | [Next Move an Entity](../../../../api-reference/more-products-apis/internal-developer-portal/entities/move-an-entity.md) |

Last updated 3 minutes ago

Was this helpful?