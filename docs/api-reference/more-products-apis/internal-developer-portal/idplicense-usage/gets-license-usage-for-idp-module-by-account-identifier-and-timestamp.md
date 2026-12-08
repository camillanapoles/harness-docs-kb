---
title: "gets-license-usage-for-idp-module-by-account-identifier-and-timestamp"
path: /api-reference/more-products-apis/internal-developer-portal/idplicense-usage/gets-license-usage-for-idp-module-by-account-identifier-and-timestamp.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Query parameters

accountIdentifier string Optional

Account identifier to get the idp license usage.

timestamp integer · int64 Optional

Responses

default

Returns an idp license usage object

application/json

status string · enum Optional Possible values:

metaData object Optional

correlationId string Optional

get/idp/api/usage/IDP

```
GET /idp/api/usage/IDP HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "status": "SUCCESS",
 "data": {
  "accountIdentifier": "text",
  "module": "text",
  "timestamp": 1,
  "activeDevelopers": {
   "count": 1,
   "displayName": "text",
   "references": [
    {
     "name": "text",
     "displayName": "text",
     "identifier": "text",
     "projectIdentifier": "text",
     "orgIdentifier": "text",
     "accountIdentifier": "text",
     "count": 1
    }
   ]
  }
 },
 "metaData": {},
 "correlationId": "text"
}
```
| [Previous IDPLicense Usage](../../../../api-reference/more-products-apis/internal-developer-portal/idplicense-usage.md) | [Next IDP Execution Config](../../../../api-reference/more-products-apis/internal-developer-portal/idp-execution-config.md) |

Last updated 3 minutes ago

Was this helpful?