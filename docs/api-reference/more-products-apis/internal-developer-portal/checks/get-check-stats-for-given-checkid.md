---
title: "get-check-stats-for-given-checkid"
path: /api-reference/more-products-apis/internal-developer-portal/checks/get-check-stats-for-given-checkid.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get check stats for given checkId

get

Authorizations

Path parameters

check-id string Required

Check Identifier

Query parameters

custom boolean Optional

Type of checks to be returned

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for check stats

application/json

CheckStatsResponse

name string Required

timestamp integer · int64 Optional

get/v1/checks/\{check-id\}/stats

```
GET /v1/checks/{check-id}/stats HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "name": "text",
 "timestamp": 1,
 "stats": [
  {
   "name": "text",
   "namespace": "text",
   "owner": "text",
   "system": "text",
   "kind": "text",
   "type": "text",
   "status": "text"
  }
 ]
}
```
| [Previous Get check graph data for given checkId](../../../../api-reference/more-products-apis/internal-developer-portal/checks/get-check-graph-data-for-given-checkid.md) | [Next Get tags for checks](../../../../api-reference/more-products-apis/internal-developer-portal/checks/get-tags-for-checks.md) |

Last updated 3 minutes ago

Was this helpful?