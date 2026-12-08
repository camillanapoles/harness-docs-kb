---
title: "delete-check-details-for-given-checkid"
path: /api-reference/more-products-apis/internal-developer-portal/checks/delete-check-details-for-given-checkid.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Delete check details for given checkId

delete

Authorizations

Path parameters

check-id string Required

Check Identifier

Query parameters

force\_delete boolean Optional

This is used if an entity need to be force deleted

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/checks/\{check-id\}

```
DELETE /v1/checks/{check-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update check details for given checkId](../../../../api-reference/more-products-apis/internal-developer-portal/checks/update-check-details-for-given-checkid.md) | [Next Get check graph data for given checkId](../../../../api-reference/more-products-apis/internal-developer-portal/checks/get-check-graph-data-for-given-checkid.md) |

Last updated 3 minutes ago

Was this helpful?