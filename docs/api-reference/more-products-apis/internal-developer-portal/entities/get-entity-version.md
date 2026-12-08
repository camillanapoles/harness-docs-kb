---
title: "get-entity-version"
path: /api-reference/more-products-apis/internal-developer-portal/entities/get-entity-version.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Entity Version.

get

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

200

Entity Version response body

application/json

org\_name string Optional

project\_name string Optional

scope string · enum Optional Possible values:

yaml string Required

description string Optional

deprecated boolean Optional

deprecatedAt integer · int64 Optional

stable boolean Optional

created integer · int64 Optional

updated integer · int64 Optional

governance\_metadata object Optional

OPA policy evaluation metadata. Present only when OPA governance is enabled for IDP catalog entities.

get/v1/entities/\{scope\}/\{kind\}/\{identifier\}/versions/\{version\}

```
GET /v1/entities/{scope}/{kind}/{identifier}/versions/{version} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "identifier": "text",
 "orgIdentifier": "text",
 "org_name": "text",
 "projectIdentifier": "text",
 "project_name": "text",
 "scope": "ACCOUNT",
 "kind": "text",
 "yaml": "text",
 "version": "text",
 "description": "text",
 "deprecated": true,
 "deprecatedAt": 1,
 "stable": true,
 "created": 1,
 "updated": 1,
 "governance_metadata": {}
}
```
| [Previous Delete a Entity](../../../../api-reference/more-products-apis/internal-developer-portal/entities/delete-a-entity.md) | [Next Update an EntityVersion](../../../../api-reference/more-products-apis/internal-developer-portal/entities/update-an-entityversion.md) |

Last updated 2 minutes ago

Was this helpful?