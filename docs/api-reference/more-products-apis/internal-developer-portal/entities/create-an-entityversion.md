---
title: "create-an-entityversion"
path: /api-reference/more-products-apis/internal-developer-portal/entities/create-an-entityversion.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Create an EntityVersion.

post

Authorizations

Query parameters

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Entity Version Create Request Body

yaml string Required

Entity YAML \(to be passed as a String\).

version string Required

Version of the Entity.

description string Optional

Description of the EntityVersion. Will inherit the description from the Entity if not provided.

deprecated boolean Optional

Is the EntityVersion deprecated.

stable boolean Optional

Is the EntityVersion stable. Only one EntityVersion can be stable at a time.

Responses

201

Entity Version response body

application/json

identifier string Required

org\_name string Optional

project\_name string Optional

scope string · enum Optional Possible values:

kind string Required

deprecatedAt integer · int64 Optional

created integer · int64 Optional

updated integer · int64 Optional

governance\_metadata object Optional

OPA policy evaluation metadata. Present only when OPA governance is enabled for IDP catalog entities.

post/v1/entities/versions

```
POST /v1/entities/versions HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 85

{
 "yaml": "text",
 "version": "text",
 "description": "text",
 "deprecated": true,
 "stable": true
}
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
| [Previous Create a Entity](../../../../api-reference/more-products-apis/internal-developer-portal/entities/create-a-entity.md) | [Next Get Entity Tables](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entity-tables.md) |

Last updated 2 minutes ago

Was this helpful?