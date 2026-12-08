---
title: "updates-multiple-backstage-env-variables"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/updates-multiple-backstage-env-variables.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Updates the multiple backstage env variables specified in the request

put

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Example response

application/json

put/v1/backstage-env-variables/batch

```
PUT /v1/backstage-env-variables/batch HTTP/1.1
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
| [Previous Creates Multiple backstage env variables](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/creates-multiple-backstage-env-variables.md) | [Next Deletes Multiple backstage env variables](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/deletes-multiple-backstage-env-variables.md) |

Last updated 2 minutes ago

Was this helpful?