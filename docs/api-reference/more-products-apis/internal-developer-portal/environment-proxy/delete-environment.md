---
title: "delete-environment"
path: /api-reference/more-products-apis/internal-developer-portal/environment-proxy/delete-environment.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

delete

Authorizations

Path parameters

environment-id string Required

Query parameters

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

OK

```
No content
```
delete/v1/idp-environments/\{environment-id\}

```
DELETE /v1/idp-environments/{environment-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update Compile And Execute Environment](../../../../api-reference/more-products-apis/internal-developer-portal/environment-proxy/update-compile-and-execute-environment.md) | [Next Graph](../../../../api-reference/more-products-apis/internal-developer-portal/graph.md) |

Last updated 3 minutes ago

Was this helpful?