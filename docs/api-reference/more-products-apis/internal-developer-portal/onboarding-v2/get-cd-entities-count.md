---
title: "get-cd-entities-count"
path: /api-reference/more-products-apis/internal-developer-portal/onboarding-v2/get-cd-entities-count.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get CD entities count

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for onboarding CD entities count

application/json

cd\_entities\_count integer · int32 Required

get/v2/onboarding/cd-entities-count

```
GET /v2/onboarding/cd-entities-count HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "cd_entities_count": 1
}
```
| [Previous Onboarding V2](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-v2.md) | [Next Fetch CD entities as IDP entities for import](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-v2/fetch-cd-entities-as-idp-entities-for-import.md) |

Last updated 2 minutes ago

Was this helpful?