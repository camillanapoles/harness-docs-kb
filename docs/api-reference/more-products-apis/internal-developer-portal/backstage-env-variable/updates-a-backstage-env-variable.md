---
title: "updates-a-backstage-env-variable"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/updates-a-backstage-env-variable.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Updates the specified backstage env variable

put

Authorizations

Path parameters

backstage-env-variable string Required

Identifier field of the backstage env variable the resource is scoped to

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Example response

application/json

put/v1/backstage-env-variables/\{backstage-env-variable\}

```
PUT /v1/backstage-env-variables/{backstage-env-variable} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 96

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
| [Previous Get Backstage Environment Variable](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/get-backstage-environment-variable.md) | [Next List Backstage Env Variables](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/list-backstage-env-variables.md) |

Last updated 2 minutes ago

Was this helpful?