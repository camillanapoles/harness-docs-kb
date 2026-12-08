---
title: "delete-a-group"
path: /api-reference/more-products-apis/internal-developer-portal/groups/delete-a-group.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

delete

Path parameters

group-identifier string Required

Query parameters

projectIdentifier string Optional

Project identifier

orgIdentifier string Optional

Organization identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/groups/\{group-identifier\}

```
DELETE /v1/groups/{group-identifier} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Get Group Details](../../../../api-reference/more-products-apis/internal-developer-portal/groups/get-group-details.md) | [Next Get all groups for account](../../../../api-reference/more-products-apis/internal-developer-portal/groups/get-all-groups-for-account.md) |

Last updated 3 minutes ago

Was this helpful?