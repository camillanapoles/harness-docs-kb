---
title: "import-cd-entities-into-idp"
path: /api-reference/more-products-apis/internal-developer-portal/onboarding-v2/import-cd-entities-into-idp.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Import CD Entities into IDP

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

type string · enum Required Possible values:

entities string\[\]Optional

Responses

200

Response for onboarding import cd entities

application/json

status string Required

post/v2/onboarding/import-cd-entities

```
POST /v2/onboarding/import-cd-entities HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 218

{
 "type": "SAMPLE",
 "entities": [
  "text"
 ],
 "write_to": {
  "type": "git",
  "connector_identifier": "text",
  "read_validation_details": {
   "file_url": "text"
  },
  "write_validation_details": {
   "repository": "text",
   "branch": "text",
   "path": "text"
  }
 }
}
```
```
{
 "status": "text"
}
```
| [Previous Get Onboarding Status](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-v2/get-onboarding-status.md) | [Next Post onboarding skip](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-v2/post-onboarding-skip.md) |

Last updated 2 minutes ago

Was this helpful?