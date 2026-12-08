---
title: "get-all-plugin-requests-for-an-account-v2"
path: /api-reference/more-products-apis/internal-developer-portal/plugin-info-v2/get-all-plugin-requests-for-an-account-v2.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get all plugin requests for an account V2

get

Authorizations

Query parameters

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 Optional

Pagination: Number of items to return

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Returns all plugin requests for an account V2

application/json

get/v2/plugin/request

```
GET /v2/plugin/request HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "plugin_requests": [
  {
   "name": "text",
   "creator": "text",
   "package_link": "text",
   "doc_link": "text",
   "identifier": "text",
   "status": "IN_PROGRESS"
  }
 ]
}
```
| [Previous Plugin Info V2](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info-v2.md) | [Next Request for a Plugin V2](../../../../api-reference/more-products-apis/internal-developer-portal/plugin-info-v2/request-for-a-plugin-v2.md) |

Last updated 2 minutes ago

Was this helpful?