---
title: "generate-yaml-definition-for-entity"
path: /api-reference/more-products-apis/internal-developer-portal/onboarding-resource/generate-yaml-definition-for-entity.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Generate YAML Definition for entity

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Request to generate yaml for any one entity if provided or generate sample entity yaml definition

Responses

200

Response contianing entity yaml definition and description about the entity

application/json

post/v1/onboarding/generate-yaml

```
POST /v1/onboarding/generate-yaml HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 57

{
 "entities": [
  {
   "identifier": "text",
   "entity_type": "text"
  }
 ]
}
```
```
{
 "generated_yaml": {
  "yaml_def": "text",
  "description": "text"
 }
}
```
| [Previous Import Harness Entities to IDP](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-resource/import-harness-entities-to-idp.md) | [Next Onboarding V2](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-v2.md) |

Last updated 2 minutes ago

Was this helpful?