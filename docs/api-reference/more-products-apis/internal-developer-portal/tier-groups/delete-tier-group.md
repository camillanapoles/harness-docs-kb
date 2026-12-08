---
title: "delete-tier-group"
path: /api-reference/more-products-apis/internal-developer-portal/tier-groups/delete-tier-group.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Delete tier group if not referenced by any scorecard

delete

Authorizations

Path parameters

tier-group-id string Required

Tier Group Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/tier-groups/\{tier-group-id\}

```
DELETE /v1/tier-groups/{tier-group-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update tier group](../../../../api-reference/more-products-apis/internal-developer-portal/tier-groups/update-tier-group.md) | [Next Scorecard](../../../../api-reference/more-products-apis/internal-developer-portal/scorecard.md) |

Last updated 2 minutes ago

Was this helpful?