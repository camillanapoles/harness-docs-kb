---
title: "update-a-plugin-request-status-for-an-account-v2"
path: /api-reference/more-products-apis/internal-developer-portal/plugin-info-v2/update-a-plugin-request-status-for-an-account-v2.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update a plugin request status for an account V2

put

Authorizations

Path parameters

plugin-id string Required

Plugin Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

status string · enum Required Possible values:

Responses

200

Returns plugin request for an account

application/json

Returns plugin request for an account V2

put/v2/plugin/request/\{plugin-id\}

```
PUT /v2/plugin/request/{plugin-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 24

{
 "status": "IN_PROGRESS"
}
```
```
{
 "plugin_request": {
  "name": "text",
  "creator": "text",
  "package_link": "text",
  "doc_link": "text",
  "identifier": "text",
  "status": "IN_PROGRESS"
 }
}
```
| [Previous Request for a Plugin V2](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info-v2/request-for-a-plugin-v2.md) | [Next IDP Service API Reference](../../../../api-reference/more-products-apis/internal-developer-portal/idp-service-api-reference.md) |

Last updated 2 minutes ago

Was this helpful?