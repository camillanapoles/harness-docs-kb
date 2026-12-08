---
title: "create-or-update-an-entity-table"
path: /api-reference/more-products-apis/internal-developer-portal/entities/create-or-update-an-entity-table.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Create or Update an Entity Table.

post

Authorizations

Query parameters

kind string Optional

Kinds on which the Entities are filtered.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Entity Table Create Request Body

Responses

201

Entity Table response body

application/json

Entity Table Response

identifier string Optional

Identifier of the entity table.

name string Optional

Name of the entity table.

Kind of the entity table.

post/v1/entities/tables

```
POST /v1/entities/tables HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 191

{
 "column_details": [
  {
   "id": "text",
   "type": "text",
   "header_name": "text",
   "accessor_key": "text",
   "size": 1,
   "description": "text",
   "harness_managed": true,
   "visible": true,
   "pinned": "text",
   "properties": {}
  }
 ]
}
```
```
{
 "identifier": "text",
 "name": "text",
 "kind": "text",
 "column_details": [
  {
   "id": "text",
   "type": "text",
   "header_name": "text",
   "accessor_key": "text",
   "size": 1,
   "description": "text",
   "harness_managed": true,
   "visible": true,
   "pinned": "text",
   "properties": {}
  }
 ]
}
```
| [Previous Get Entity Tables](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entity-tables.md) | [Next Get Entity](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entity.md) |

Last updated 2 minutes ago

Was this helpful?