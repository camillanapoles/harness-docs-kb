---
title: "delete-an-entityversion"
path: /api-reference/more-products-apis/internal-developer-portal/entities/delete-an-entityversion.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Delete an EntityVersion

delete

Authorizations

Path parameters

scope string Required

Scope

kind string Required

Kind

identifier string Required

Identifier

version string Required

version

Query parameters

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/entities/\{scope\}/\{kind\}/\{identifier\}/versions/\{version\}

```
DELETE /v1/entities/{scope}/{kind}/{identifier}/versions/{version} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update an EntityVersion](../../../../api-reference/more-products-apis/internal-developer-portal/entities/update-an-entityversion.md) | [Next Get paginated environments for a blueprint](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-paginated-environments-for-a-blueprint.md) |

Last updated 2 minutes ago

Was this helpful?