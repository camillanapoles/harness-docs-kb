---
title: "get-onboarding-status"
path: /api-reference/more-products-apis/internal-developer-portal/onboarding-v2/get-onboarding-status.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Onboarding Status

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for onboarding status

application/json

status string · enum Required Possible values:

get/v2/onboarding/status

```
GET /v2/onboarding/status HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "status": "GET_STARTED"
}
```
| [Previous Generate YAML Definition for IDP](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-v2/generate-yaml-definition-for-idp.md) | [Next Import CD Entities into IDP](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-v2/import-cd-entities-into-idp.md) |

Last updated 2 minutes ago

Was this helpful?