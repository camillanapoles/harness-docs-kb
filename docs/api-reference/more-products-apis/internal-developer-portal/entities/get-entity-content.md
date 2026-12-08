---
title: "get-entity-content"
path: /api-reference/more-products-apis/internal-developer-portal/entities/get-entity-content.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get file content associated with a catalog entity from GCS.

get

Authorizations

Path parameters

scope string Required

Scope

kind string Required

Kind

identifier string Required

Identifier

Query parameters

path string Required

File path within the entity content

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

File content

text/plain

string Optional

400

Bad Request

404

Entity or file not found

get/v1/entities/\{scope\}/\{kind\}/\{identifier\}/content

```
GET /v1/entities/{scope}/{kind}/{identifier}/content?path=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
text
```
| [Previous Get paginated entities associated with an entity](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-paginated-entities-associated-with-an-entity.md) | [Next Get Entity Versions](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entity-versions.md) |

Last updated 3 minutes ago

Was this helpful?