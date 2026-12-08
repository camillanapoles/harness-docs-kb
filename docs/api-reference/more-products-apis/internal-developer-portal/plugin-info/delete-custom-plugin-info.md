---
title: "delete-custom-plugin-info"
path: /api-reference/more-products-apis/internal-developer-portal/plugin-info/delete-custom-plugin-info.md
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

Plugin Identifier

Query parameters

plugin\_name string Optional

Plugin name for filtering

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/plugins-info/\{plugin-id\}

```
DELETE /v1/plugins-info/{plugin-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update custom plugin info](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info/update-custom-plugin-info.md) | [Next List Available Backstage Plugins](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info/list-available-backstage-plugins.md) |

Last updated 2 minutes ago

Was this helpful?