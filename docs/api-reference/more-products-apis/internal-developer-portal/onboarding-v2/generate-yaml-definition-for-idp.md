---
title: "generate-yaml-definition-for-idp"
path: /api-reference/more-products-apis/internal-developer-portal/onboarding-v2/generate-yaml-definition-for-idp.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Generate YAML Definition for IDP

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

type string · enum Required Possible values:

entity\_identifier string Optional

Responses

200

Response for onboarding generate yaml definition

application/json

yaml\_def\_desc string Required

yaml\_def string Required

post/v2/onboarding/generate-yaml-def

```
POST /v2/onboarding/generate-yaml-def HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 44

{
 "type": "SAMPLE",
 "entity_identifier": "text"
}
```
```
{
 "yaml_def_desc": "text",
 "yaml_def": "text"
}
```
| [Previous Fetch CD entities as IDP entities for import](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-v2/fetch-cd-entities-as-idp-entities-for-import.md) | [Next Get Onboarding Status](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-v2/get-onboarding-status.md) |

Last updated 2 minutes ago

Was this helpful?