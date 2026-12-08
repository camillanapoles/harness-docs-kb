---
title: "update-an-entityversion"
path: /api-reference/more-products-apis/internal-developer-portal/entities/update-an-entityversion.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update the mutable fields of an EntityVersion.

put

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

Body

Entity Version Update Request Body

description string Optional

Description of the EntityVersion.

deprecated boolean Optional

Is the EntityVersion deprecated.

stable boolean Optional

Is the EntityVersion stable. Only one EntityVersion can be stable at a time.

yaml string Optional

\(to be passed as a String\).

Responses

200

Entity Version response body

application/json

org\_name string Optional

project\_name string Optional

scope string · enum Optional Possible values:

yaml string Required

deprecatedAt integer · int64 Optional

created integer · int64 Optional

updated integer · int64 Optional

governance\_metadata object Optional

OPA policy evaluation metadata. Present only when OPA governance is enabled for IDP catalog entities.

put/v1/entities/\{scope\}/\{kind\}/\{identifier\}/versions/\{version\}

```
PUT /v1/entities/{scope}/{kind}/{identifier}/versions/{version} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 68

{
 "description": "text",
 "deprecated": true,
 "stable": true,
 "yaml": "text"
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
| [Previous Get Entity Version](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entity-version.md) | [Next Delete an EntityVersion](../../../../api-reference/more-products-apis/internal-developer-portal/entities/delete-an-entityversion.md) |

Last updated 2 minutes ago

Was this helpful?