---
title: "resolve-backstage-environment-variables"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/resolve-backstage-environment-variables.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Returns a list of backstage env variables with their decrypted values for the given account

get

Authorizations

Query parameters

namespace string Optional

Namespace from where the request is being made

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Returns encrypted string of list of env variables with the decrypted value

application/json

resolved\_env\_variables string Optional

get/v1/backstage-env-variables/resolve

```
GET /v1/backstage-env-variables/resolve HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "resolved_env_variables": "text"
}
```
| [Previous Reload backstage env variables](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/reload-backstage-env-variables.md) | [Next Sync Backstage Environment Variables](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/sync-backstage-environment-variables.md) |

Last updated 2 minutes ago

Was this helpful?