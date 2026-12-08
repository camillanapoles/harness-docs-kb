---
title: "delete-action"
path: /api-reference/more-products-apis/internal-developer-portal/actions/delete-action.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Delete an Action version

delete

Authorizations

Path parameters

identifier string Required

version string Required

Query parameters

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/actions/\{identifier\}/versions/\{version\}

```
DELETE /v1/actions/{identifier}/versions/{version} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update Action](../../../../api-reference/more-products-apis/internal-developer-portal/actions/update-action.md) | [Next List Action Versions](../../../../api-reference/more-products-apis/internal-developer-portal/actions/list-action-versions.md) |

Last updated 2 minutes ago

Was this helpful?