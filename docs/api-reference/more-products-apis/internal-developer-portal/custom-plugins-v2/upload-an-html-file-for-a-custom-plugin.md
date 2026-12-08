---
title: "upload-an-html-file-for-a-custom-plugin"
path: /api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/upload-an-html-file-for-a-custom-plugin.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Authorizations

Path parameters

plugin-id string Required

Header parameters

Harness-Account string Optional

Account identifier

Body

Responses

200

HTML file uploaded successfully

```
No content
```
400

Unsupported file format

404

Plugin not found

post/v2/custom-plugins/\{plugin-id\}/file

```
POST /v2/custom-plugins/{plugin-id}/file HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: multipart/form-data
Accept: */*
Content-Length: 239

{
 "file": {
  "type": "text",
  "parameters": {
   "ANY_ADDITIONAL_PROPERTY": "text"
  },
  "fileName": "text",
  "creationDate": "2026-01-01T00:00:00.000Z",
  "modificationDate": "2026-01-01T00:00:00.000Z",
  "readDate": "2026-01-01T00:00:00.000Z",
  "size": 1,
  "name": "text"
 }
}
```
| [Previous Preview the HTML file content of a custom plugin \(read file content\)](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/preview-the-html-file-content-of-a-custom-plugin-read-file-content.md) | [Next Delete the HTML file of a custom plugin](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/delete-the-html-file-of-a-custom-plugin.md) |

Last updated 3 minutes ago

Was this helpful?