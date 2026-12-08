---
title: "delete-the-html-file-of-a-custom-plugin"
path: /api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/delete-the-html-file-of-a-custom-plugin.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

delete

Authorizations

Path parameters

plugin-id string Required

Header parameters

Harness-Account string Optional

Account identifier

Responses

204

HTML file deleted successfully

```
No content
```
404

Plugin or file not found

delete/v2/custom-plugins/\{plugin-id\}/file

```
DELETE /v2/custom-plugins/{plugin-id}/file HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Upload an HTML file for a custom plugin](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/upload-an-html-file-for-a-custom-plugin.md) | [Next IDPLicense Usage](../../../../api-reference/more-products-apis/internal-developer-portal/idplicense-usage.md) |

Last updated 3 minutes ago

Was this helpful?