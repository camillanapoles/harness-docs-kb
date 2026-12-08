---
title: "post-onboarding-skip"
path: /api-reference/more-products-apis/internal-developer-portal/onboarding-v2/post-onboarding-skip.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Post onboarding skip

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

skipped\_at string · enum Required Possible values:

Responses

200

Response for post onboarding skip

application/json

status string Required

post/v2/onboarding/skip

```
POST /v2/onboarding/skip HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 28

{
 "skipped_at": "GET_STARTED"
}
```
```
{
 "status": "text"
}
```
| [Previous Import CD Entities into IDP](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-v2/import-cd-entities-into-idp.md) | [Next Persona Views](../../../../api-reference/more-products-apis/internal-developer-portal/persona-views.md) |

Last updated 2 minutes ago

Was this helpful?