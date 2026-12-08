---
title: "get-deprecated-tags-for-idp"
path: /api-reference/more-products-apis/internal-developer-portal/idp-execution-config/get-deprecated-tags-for-idp.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Query parameters

accountIdentifier string Required

Responses

400

Bad Request

This is Failure entity as defied in Harness

status string · enum Optional Possible values:

code string · enum Optional Possible values:

message string Optional

correlationId string Optional

403

Unauthorized

500

Internal server error

default

List of deprecated tags for IDP image tags

application/json

get/idp/execution-config

```
GET /idp/execution-config?accountIdentifier=text HTTP/1.1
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
| [Previous IDP Execution Config](../../../../api-reference/more-products-apis/internal-developer-portal/idp-execution-config.md) | [Next Delete Execution Config for IDP image tags and use default configs](../../../../api-reference/more-products-apis/internal-developer-portal/idp-execution-config/delete-execution-config-for-idp-image-tags-and-use-default-configs.md) |

Last updated 3 minutes ago

Was this helpful?