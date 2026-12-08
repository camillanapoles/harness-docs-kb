---
title: "request-for-a-plugin-v2"
path: /api-reference/more-products-apis/internal-developer-portal/plugin-info-v2/request-for-a-plugin-v2.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Request for a Plugin V2

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

identifier string Required

status string · enum Required Possible values:

Responses

201

Created

```
No content
```
post/v2/plugin/request

```
POST /v2/plugin/request HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 44

{
 "identifier": "text",
 "status": "IN_PROGRESS"
}
```
| [Previous Get all plugin requests for an account V2](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info-v2/get-all-plugin-requests-for-an-account-v2.md) | [Next Update a plugin request status for an account V2](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info-v2/update-a-plugin-request-status-for-an-account-v2.md) |

Last updated 2 minutes ago

Was this helpful?