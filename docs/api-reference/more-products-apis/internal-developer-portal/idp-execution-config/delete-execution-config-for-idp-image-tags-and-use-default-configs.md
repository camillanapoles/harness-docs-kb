---
title: "delete-execution-config-for-idp-image-tags-and-use-default-configs"
path: /api-reference/more-products-apis/internal-developer-portal/idp-execution-config/delete-execution-config-for-idp-image-tags-and-use-default-configs.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

delete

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

True or False

application/json

delete/idp/execution-config

```
DELETE /idp/execution-config?accountIdentifier=text HTTP/1.1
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
| [Previous Get deprecated tags for IDP](../../../../api-reference/more-products-apis/internal-developer-portal/idp-execution-config/get-deprecated-tags-for-idp.md) | [Next Get Customer's current Execution Config for IDP image tags](../../../../api-reference/more-products-apis/internal-developer-portal/idp-execution-config/get-customers-current-execution-config-for-idp-image-tags.md) |

Last updated 3 minutes ago

Was this helpful?