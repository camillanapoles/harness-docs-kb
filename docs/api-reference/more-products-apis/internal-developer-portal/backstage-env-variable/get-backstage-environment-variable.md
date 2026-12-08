---
title: "get-backstage-environment-variable"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/get-backstage-environment-variable.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get backstage environment variable mapping for a given backstage env variable

get

Authorizations

Path parameters

backstage-env-variable string Required

Identifier field of the backstage env variable the resource is scoped to

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/backstage-env-variables/\{backstage-env-variable\}

```
GET /v1/backstage-env-variables/{backstage-env-variable} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "env_variable": {
  "identifier": "text",
  "env_name": "text",
  "created": 1,
  "updated": 1,
  "type": "Config"
 }
}
```
| [Previous Deletes Multiple backstage env variables](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/deletes-multiple-backstage-env-variables.md) | [Next Updates a backstage env variable](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/updates-a-backstage-env-variable.md) |

Last updated 2 minutes ago

Was this helpful?