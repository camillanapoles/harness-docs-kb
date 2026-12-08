---
title: "delete-a-catalog-view"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-views/delete-a-catalog-view.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Deletes a view of the calling user. This frees one of the 10 views a user can keep.

delete

Authorizations

Query parameters

viewId string Required

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

The view is deleted.

```
No content
```
400

The caller has no user.

404

The caller has no such view.

delete/v1/catalog/view

```
DELETE /v1/catalog/view?viewId=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update a catalog view](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-views/update-a-catalog-view.md) | [Next List the saved catalog views of the caller](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-views/list-the-saved-catalog-views-of-the-caller.md) |

Last updated 3 minutes ago

Was this helpful?