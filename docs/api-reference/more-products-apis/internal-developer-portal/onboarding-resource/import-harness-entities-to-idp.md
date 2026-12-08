---
title: "import-harness-entities-to-idp"
path: /api-reference/more-products-apis/internal-developer-portal/onboarding-resource/import-harness-entities-to-idp.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Import Harness Entities to IDP

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Abstract base for import entities

type string · enum Required Possible values:

Responses

200

Response for import / save harness entities to IDP

application/json

status string Required

post/v1/onboarding/import-harness-entities

```
POST /v1/onboarding/import-harness-entities HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 152

{
 "type": "All",
 "catalog_connector_info": {
  "connector": {
   "identifier": "text",
   "type": "Github",
   "message": "text"
  },
  "repo": "text",
  "branch": "text",
  "path": "text"
 }
}
```
```
{
 "status": "text"
}
```
| [Previous Get Harness Entities Count](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-resource/get-harness-entities-count.md) | [Next Generate YAML Definition for entity](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-resource/generate-yaml-definition-for-entity.md) |

Last updated 2 minutes ago

Was this helpful?