---
title: "save-auth-info"
path: /api-reference/more-products-apis/internal-developer-portal/auth-info/save-auth-info.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Save auth details for given authId

post

Authorizations

Path parameters

auth-id string Required

Auth Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

201

Example response

application/json

post/v1/auth-info/\{auth-id\}

```
POST /v1/auth-info/{auth-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 99

{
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
```
```
[
 {
  "env_variable": {
   "identifier": "text",
   "env_name": "text",
   "created": 1,
   "updated": 1,
   "type": "Config"
  }
 }
]
```
| [Previous Get Auth Info](../../../../api-reference/more-products-apis/internal-developer-portal/auth-info/get-auth-info.md) | [Next Custom Plugins](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins.md) |

Last updated 2 minutes ago

Was this helpful?