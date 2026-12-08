---
title: "get-merged-app-config-for-account"
path: /api-reference/more-products-apis/internal-developer-portal/app-config/get-merged-app-config-for-account.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Returns merged app config for account in string format

application/json

merged\_app\_config string Optional

get/v1/app-config/merged

```
GET /v1/app-config/merged HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "merged_app_config": "text"
}
```
| [Previous App Config](../../../../api-reference/more-products-apis/internal-developer-portal/app-config.md) | [Next Save Or Update Plugin Config](../../../../api-reference/more-products-apis/internal-developer-portal/app-config/save-or-update-plugin-config.md) |

Last updated 2 minutes ago

Was this helpful?