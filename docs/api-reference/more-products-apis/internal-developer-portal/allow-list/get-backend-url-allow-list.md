---
title: "get-backend-url-allow-list"
path: /api-reference/more-products-apis/internal-developer-portal/allow-list/get-backend-url-allow-list.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get backend url allow list

get

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response containing backend url allow list

application/json

get/v1/allow-list

```
GET /v1/allow-list HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "allow": [
  {
   "host": "text",
   "paths": [
    "text"
   ]
  }
 ]
}
```
| [Previous Allow List](../../../../api-reference/more-products-apis/internal-developer-portal/allow-list.md) | [Next Save backend url allow list](../../../../api-reference/more-products-apis/internal-developer-portal/allow-list/save-backend-url-allow-list.md) |

Last updated 2 minutes ago

Was this helpful?