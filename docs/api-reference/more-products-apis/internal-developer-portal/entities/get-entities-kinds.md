---
title: "get-entities-kinds"
path: /api-reference/more-products-apis/internal-developer-portal/entities/get-entities-kinds.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Entities Kinds.

get

Authorizations

Query parameters

accountIdentifier string Required

Account identifier

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Entity Kinds response body

application/json

kind string Optional

display\_name string Optional

description string Optional

total integer · int32 Optional

get/v1/entities/kinds

```
GET /v1/entities/kinds?accountIdentifier=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 {
  "kind": "text",
  "display_name": "text",
  "description": "text",
  "total": 1
 }
]
```
| [Previous Get Entities Groups](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entities-groups.md) | [Next Get paginated entities associated with an entity](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-paginated-entities-associated-with-an-entity.md) |

Last updated 2 minutes ago

Was this helpful?