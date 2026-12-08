---
title: "convert-a-entity"
path: /api-reference/more-products-apis/internal-developer-portal/entities/convert-a-entity.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Convert an Entity.

post

Authorizations

Path parameters

option string Required

Convert option

Query parameters

entity\_ref string Optional

Entity reference of the entity to be converted

branch\_name string Optional

Name of the branch \(for Git Experience\).

connector\_ref string Optional

Identifier of the Harness Connector used for CRUD operations on the Entity \(for Git Experience\).

repo\_name string Optional

Name of the repository \(for Git Experience\).

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Entity Request Body

yaml string Required

Entity YAML \(to be passed as a String\).

Responses

200

Entity convert response body

application/json

Entity Convert Body

post/v1/entities/convert/\{option\}

```
POST /v1/entities/convert/{option} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 15

```
{
"yaml": "text"
}
```
| [Previous Entities](../../../../api-reference/more-products-apis/internal-developer-portal/entities.md) | [Next Get Entities](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entities.md) |

Last updated 2 minutes ago

Was this helpful?