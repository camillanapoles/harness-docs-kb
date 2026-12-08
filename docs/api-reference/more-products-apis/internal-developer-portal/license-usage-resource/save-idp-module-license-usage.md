---
title: "save-idp-module-license-usage"
path: /api-reference/more-products-apis/internal-developer-portal/license-usage-resource/save-idp-module-license-usage.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Save IDP module license usage

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

User details and accessedAt to capture license usage

user\_identifier string Required

email string Required

user\_name string Required

accessed\_at integer · int64 Required

Responses

200

Response for license usage save

application/json

status string Required

post/v1/license/usage/save

```
POST /v1/license/usage/save HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 76

{
 "user_identifier": "text",
 "email": "text",
 "user_name": "text",
 "accessed_at": 1
}
```
```
{
 "status": "text"
}
```
| [Previous License Usage Resource](../../../../api-reference/more-products-apis/internal-developer-portal/license-usage-resource.md) | [Next Idp Proxy Service](../../../../api-reference/more-products-apis/internal-developer-portal/idp-proxy-service.md) |

Last updated 2 minutes ago

Was this helpful?