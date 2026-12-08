---
title: "request-for-a-plugin"
path: /api-reference/more-products-apis/internal-developer-portal/plugin-info/request-for-a-plugin.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Request for a Plugin

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Details of the plugin being requested

name string Required

creator string Required

package\_link string Required

doc\_link string Required

Responses

201

Created

```
No content
```
post/v1/plugin/request

```
POST /v1/plugin/request HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 72

{
 "name": "text",
 "creator": "text",
 "package_link": "text",
 "doc_link": "text"
}
```
| [Previous Get all plugin requests for an account](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info/get-all-plugin-requests-for-an-account.md) | [Next List Available Plugins](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info/list-available-plugins.md) |

Last updated 2 minutes ago

Was this helpful?