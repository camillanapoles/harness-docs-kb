---
title: "preview-the-html-file-content-of-a-custom-plugin-read-file-content"
path: /api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/preview-the-html-file-content-of-a-custom-plugin-read-file-content.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Authorizations

Path parameters

plugin-id string Required

Header parameters

Harness-Account string Optional

Account identifier

Responses

200

HTML file content

text/html

string Optional

404

Plugin or file not found

get/v2/custom-plugins/\{plugin-id\}/file

```
GET /v2/custom-plugins/{plugin-id}/file HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
text
```
| [Previous Delete custom plugin v2 details for given pluginId](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/delete-custom-plugin-v2-details-for-given-pluginid.md) | [Next Upload an HTML file for a custom plugin](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/upload-an-html-file-for-a-custom-plugin.md) |

Last updated 3 minutes ago

Was this helpful?