---
title: "sync-backstage-environment-variables"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/sync-backstage-environment-variables.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Synchronize all backstage environment variables mapping for a given account

put

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
put/v1/backstage-env-variables/sync

```
PUT /v1/backstage-env-variables/sync HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Resolve Backstage Environment Variables](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/resolve-backstage-environment-variables.md) | [Next Backstage Harness](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-harness.md) |

Last updated 2 minutes ago

Was this helpful?