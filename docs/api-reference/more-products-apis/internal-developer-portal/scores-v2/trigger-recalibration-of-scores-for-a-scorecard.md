---
title: "trigger-recalibration-of-scores-for-a-scorecard"
path: /api-reference/more-products-apis/internal-developer-portal/scores-v2/trigger-recalibration-of-scores-for-a-scorecard.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

API for triggering score recalibration for a scorecard

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

202

Response for async scorecard recalibrate request

application/json

post/v2/scores/recalibrate

```
POST /v2/scores/recalibrate HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 74

{
 "identifiers": {
  "scorecard_identifier": "text",
  "entity_identifier": "text"
 }
}
```
```
{
 "info": {
  "start_time": 1,
  "started_by": {
   "uuid": "text",
   "name": "text",
   "email": "text"
  }
 }
}
```
| [Previous Scores V2](../../../../api-reference/more-products-apis/internal-developer-portal/scores-v2.md) | [Next Status Info](../../../../api-reference/more-products-apis/internal-developer-portal/status-info.md) |

Last updated 2 minutes ago

Was this helpful?