---
title: "get-environment-blueprint-info"
path: /api-reference/more-products-apis/internal-developer-portal/entities/get-environment-blueprint-info.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

environment\_blueprint\_identifiers string\[\]Required

Responses

200

Example response

application/json

referenced\_by\_environments\_refs string\[\]Optional

referenced\_by\_environments\_count integer · int32 Optional

environment\_blueprint\_identifier string Optional

post/v1/entities/environment-blueprint

```
POST /v1/entities/environment-blueprint HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 46

{
 "environment_blueprint_identifiers": [
  "text"
 ]
}
```
```
[
 {
  "versions": [
   {
    "version": "text",
    "yaml": "text",
    "referenced_by_environment_refs": [
     "text"
    ]
   }
  ],
  "referenced_by_environments_refs": [
   "text"
  ],
  "referenced_by_environments_count": 1,
  "environment_blueprint_identifier": "text"
 }
]
```
| [Previous Get Entity Versions](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entity-versions.md) | [Next Get Entities Json Schema](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entities-json-schema.md) |

Last updated 3 minutes ago

Was this helpful?