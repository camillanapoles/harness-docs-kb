---
title: "reload-backstage-env-variables"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/reload-backstage-env-variables.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Reload backstage env variables

put

Authorizations

Path parameters

namespace string Required

Namespace from where the request is being made

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
put/v1/backstage-env-variables/reload/\{namespace\}

```
PUT /v1/backstage-env-variables/reload/{namespace} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous List Backstage Env Variables](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/list-backstage-env-variables.md) | [Next Resolve Backstage Environment Variables](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/resolve-backstage-environment-variables.md) |

Last updated 2 minutes ago

Was this helpful?