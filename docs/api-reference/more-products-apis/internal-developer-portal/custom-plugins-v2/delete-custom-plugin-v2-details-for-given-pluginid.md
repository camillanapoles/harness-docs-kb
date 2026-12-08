---
title: "delete-custom-plugin-v2-details-for-given-pluginid"
path: /api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/delete-custom-plugin-v2-details-for-given-pluginid.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Delete custom plugin v2

delete

Authorizations

Path parameters

plugin-id string Required

Plugin Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v2/custom-plugins/\{plugin-id\}

```
DELETE /v2/custom-plugins/{plugin-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update custom plugin v2 details for given pluginId](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/update-custom-plugin-v2-details-for-given-pluginid.md) | [Next Preview the HTML file content of a custom plugin \(read file content\)](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/preview-the-html-file-content-of-a-custom-plugin-read-file-content.md) |

Last updated 3 minutes ago

Was this helpful?