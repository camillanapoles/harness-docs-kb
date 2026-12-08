---
title: "gets-license-usage-by-module-timestamp-and-account-identifier"
path: /api-reference/more-products-apis/internal-developer-portal/usage/gets-license-usage-by-module-timestamp-and-account-identifier.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Path parameters

module string Required

A Harness platform module.

Query parameters

accountIdentifier string Optional

Account id to get the license usage.

timestamp integer · int64 Optional

CDLicenseType string Optional

Responses

400

Bad Request

This is Failure entity as defied in Harness

status string · enum Optional Possible values:

code string · enum Optional Possible values:

message string Optional

correlationId string Optional

500

Internal server error

default

Returns a license usage object

application/json

get/usage/\{module\}

```
GET /usage/{module} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "status": "SUCCESS",
 "code": "DEFAULT_ERROR_CODE",
 "message": "text",
 "correlationId": "text",
 "errors": [
  {
   "fieldId": "text",
   "error": "text"
  }
 ]
}
```
| [Previous Usage](../../../../api-reference/more-products-apis/internal-developer-portal/usage.md) | [Next App Config](../../../../api-reference/more-products-apis/internal-developer-portal/app-config.md) |

Last updated 2 minutes ago

Was this helpful?