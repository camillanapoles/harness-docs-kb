---
title: "save-backend-url-allow-list"
path: /api-reference/more-products-apis/internal-developer-portal/allow-list/save-backend-url-allow-list.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Save backend url allow list

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

201

Response containing backend url allow list

application/json

post/v1/allow-list

```
POST /v1/allow-list HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 44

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
| [Previous Get backend url allow list](../../../../api-reference/more-products-apis/internal-developer-portal/allow-list/get-backend-url-allow-list.md) | [Next Backstage Env Variable](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable.md) |

Last updated 2 minutes ago

Was this helpful?