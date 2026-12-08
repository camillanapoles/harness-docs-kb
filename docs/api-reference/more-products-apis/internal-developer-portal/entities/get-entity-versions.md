---
title: "get-entity-versions"
path: /api-reference/more-products-apis/internal-developer-portal/entities/get-entity-versions.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Entity Versions.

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

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 · max: 100 Optional

Pagination: Number of items to return

Default: `10`

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

deprecated boolean Optional

Filter versions that are deprecated or not.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

List of Entity Version response body

application/json

Entity Version Response Body

org\_name string Optional

project\_name string Optional

scope string · enum Optional Possible values:

yaml string Required

version string Required

description string Optional

deprecatedAt integer · int64 Optional

stable boolean Optional

created integer · int64 Optional

updated integer · int64 Optional

governance\_metadata object Optional

OPA policy evaluation metadata. Present only when OPA governance is enabled for IDP catalog entities.

get/v1/entities/\{scope\}/\{kind\}/\{identifier\}/versions

```
GET /v1/entities/{scope}/{kind}/{identifier}/versions HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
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
]
```
| [Previous Get Entity Content](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entity-content.md) | [Next Get Environment Blueprint Info](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-environment-blueprint-info.md) |

Last updated 3 minutes ago

Was this helpful?