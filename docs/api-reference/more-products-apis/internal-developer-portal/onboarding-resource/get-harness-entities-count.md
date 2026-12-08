---
title: "get-harness-entities-count"
path: /api-reference/more-products-apis/internal-developer-portal/onboarding-resource/get-harness-entities-count.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Harness Entities Count

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for harness entities count that can be imported to IDP

application/json

org\_count integer · int32 Required

project\_count integer · int32 Required

service\_count integer · int32 Required

get/v1/onboarding/harness-entities-count

```
GET /v1/onboarding/harness-entities-count HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "org_count": 1,
 "project_count": 1,
 "service_count": 1
}
```
| [Previous Get Harness Entities](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-resource/get-harness-entities.md) | [Next Import Harness Entities to IDP](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-resource/import-harness-entities-to-idp.md) |

Last updated 2 minutes ago

Was this helpful?