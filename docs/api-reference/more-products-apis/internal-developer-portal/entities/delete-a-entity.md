---
title: "delete-a-entity"
path: /api-reference/more-products-apis/internal-developer-portal/entities/delete-a-entity.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Delete an Entity.

delete

Authorizations

Path parameters

scope string Required

Scope

kind string Required

Kind

identifier string Required

Identifier

Query parameters

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

delete\_hierarchy\_kind\_entity boolean Optional

This is used to delete hierarchy kind entity

Default: `false`

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/entities/\{scope\}/\{kind\}/\{identifier\}

```
DELETE /v1/entities/{scope}/{kind}/{identifier} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update a Entity](../../../../api-reference/more-products-apis/internal-developer-portal/entities/update-a-entity.md) | [Next Get Entity Version](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entity-version.md) |

Last updated 2 minutes ago

Was this helpful?