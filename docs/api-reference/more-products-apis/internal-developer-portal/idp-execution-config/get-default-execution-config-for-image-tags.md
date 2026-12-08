---
title: "get-default-execution-config-for-image-tags"
path: /api-reference/more-products-apis/internal-developer-portal/idp-execution-config/get-default-execution-config-for-image-tags.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Query parameters

accountIdentifier string Required

infra string · enum Required Possible values:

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

List of default images and versions used in IDP image tags

application/json

get/idp/execution-config/get-default-config

```
GET /idp/execution-config/get-default-config?accountIdentifier=text&infra=K8 HTTP/1.1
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
| [Previous Get Customer's current Execution Config for IDP image tags](../../../../api-reference/more-products-apis/internal-developer-portal/idp-execution-config/get-customers-current-execution-config-for-idp-image-tags.md) | [Next Get deprecated tags for IDP](../../../../api-reference/more-products-apis/internal-developer-portal/idp-execution-config/get-deprecated-tags-for-idp-1.md) |

Last updated 3 minutes ago

Was this helpful?