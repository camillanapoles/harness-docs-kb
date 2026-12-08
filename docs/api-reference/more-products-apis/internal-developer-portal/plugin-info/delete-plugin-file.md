---
title: "delete-plugin-file"
path: /api-reference/more-products-apis/internal-developer-portal/plugin-info/delete-plugin-file.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

delete

Authorizations

Path parameters

plugin-id string Required

Query parameters

file-type string Optional

Type of the file

file-url string Optional

URL of the uploaded file

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/plugins-info/\{plugin-id\}/file

```
DELETE /v1/plugins-info/{plugin-id}/file HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Upload Custom Plugin File](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info/upload-custom-plugin-file.md) | [Next Get Plugin](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info/get-plugin.md) |

Last updated 2 minutes ago

Was this helpful?