---
title: "convert-entities-v2"
path: /api-reference/more-products-apis/internal-developer-portal/entities-v2/convert-entities-v2.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Convert Entities V2.

post

Authorizations

Path parameters

option string Required

Convert option

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body object · EntitiesConvertRequestBody\[\]

Entities Convert Request Body

entity\_ref string Required

Entity reference of the entity to be converted

branch\_name string Optional

Name of the branch \(for Git Experience\).

connector\_ref string Optional

Identifier of the Harness Connector used for CRUD operations on the Entity \(for Git Experience\).

repo\_name string Optional

Name of the repository \(for Git Experience\).

Responses

200

List of Entity convert response body

application/json

Entity Convert V2 Body

yaml string Required

post/v2/entities/convert/\{option\}

```
POST /v2/entities/convert/{option} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 86

[
 {
  "entity_ref": "text",
  "branch_name": "text",
  "connector_ref": "text",
  "repo_name": "text"
 }
]
```
```
[
 {
  "entity_ref": "text",
  "yaml": "text"
 }
]
```
| [Previous Entities V2](../../../../api-reference/more-products-apis/internal-developer-portal/entities-v2.md) | [Next Get Entities \(V2 Optimized\)](../../../../api-reference/more-products-apis/internal-developer-portal/entities-v2/get-entities-v2-optimized.md) |

Last updated 3 minutes ago

Was this helpful?