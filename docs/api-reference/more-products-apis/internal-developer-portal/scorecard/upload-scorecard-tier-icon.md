---
title: "upload-scorecard-tier-icon"
path: /api-reference/more-products-apis/internal-developer-portal/scorecard/upload-scorecard-tier-icon.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

file\_type string Optional

Responses

200

Example response

application/json

icon\_url string Required

post/v1/scorecard-tiers/icon

```
POST /v1/scorecard-tiers/icon HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: multipart/form-data
Accept: */*
Content-Length: 258

{
 "file_type": "text",
 "file": {
  "type": "text",
  "parameters": {
   "ANY_ADDITIONAL_PROPERTY": "text"
  },
  "fileName": "text",
  "creationDate": "2026-01-01T00:00:00.000Z",
  "modificationDate": "2026-01-01T00:00:00.000Z",
  "readDate": "2026-01-01T00:00:00.000Z",
  "size": 1,
  "name": "text"
 }
}
```
```
{
 "icon_url": "text"
}
```
| [Previous Scorecard](../../../../api-reference/more-products-apis/internal-developer-portal/scorecard.md) | [Next Account Info](../../../../api-reference/more-products-apis/internal-developer-portal/account-info.md) |

Last updated 2 minutes ago

Was this helpful?