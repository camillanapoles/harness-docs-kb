---
title: "override-execution-config-for-idp-image-tags"
path: /api-reference/more-products-apis/internal-developer-portal/idp-execution-config/override-execution-config-for-idp-image-tags.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Query parameters

infra string · enum Required Possible values:

accountIdentifier string Required

Body object · Operation\[\]

field string Required

value string Optional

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

post/idp/execution-config/update-config

```
POST /idp/execution-config/update-config?infra=K8&accountIdentifier=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 33

[
 {
  "field": "text",
  "value": "text"
 }
]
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
| [Previous Reset execution Config for IDP image tags](../../../../api-reference/more-products-apis/internal-developer-portal/idp-execution-config/reset-execution-config-for-idp-image-tags.md) | [Next External Proxy](../../../../api-reference/more-products-apis/internal-developer-portal/external-proxy.md) |

Last updated 3 minutes ago

Was this helpful?