---
title: "get-auth-info"
path: /api-reference/more-products-apis/internal-developer-portal/auth-info/get-auth-info.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get auth details for given authId

get

Authorizations

Path parameters

auth-id string Required

Auth Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response containing auth environment variables and namespace

application/json

get/v1/auth-info/\{auth-id\}

```
GET /v1/auth-info/{auth-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "authInfo": {
  "namespace": "text",
  "env_variables": [
   {
    "identifier": "text",
    "env_name": "text",
    "created": 1,
    "updated": 1,
    "type": "Config"
   }
  ]
 }
}
```
| [Previous Auth Info](../../../../api-reference/more-products-apis/internal-developer-portal/auth-info.md) | [Next Save Auth Info](../../../../api-reference/more-products-apis/internal-developer-portal/auth-info/save-auth-info.md) |

Last updated 2 minutes ago

Was this helpful?