---
title: "update-custom-plugin-v2-details-for-given-pluginid"
path: /api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/update-custom-plugin-v2-details-for-given-pluginid.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update custom plugin v2 details for given pluginId

put

Authorizations

Path parameters

plugin-id string Required

Plugin Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

name string Optional

description string Optional

icon string Optional

Responses

200

Custom Plugin V2 response body

application/json

identifier string Optional

file\_url string Optional

created\_by string Optional

created\_at number Optional

updated\_at number Optional

put/v2/custom-plugins/\{plugin-id\}

```
PUT /v2/custom-plugins/{plugin-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 50

{
 "name": "text",
 "description": "text",
 "icon": "text"
}
```
```
{
 "identifier": "text",
 "name": "text",
 "description": "text",
 "icon": "text",
 "file_url": "text",
 "created_by": "text",
 "created_at": 1,
 "updated_at": 1
}
```
| [Previous Get custom plugin v2 details for given pluginId](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/get-custom-plugin-v2-details-for-given-pluginid.md) | [Next Delete custom plugin v2 details for given pluginId](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/delete-custom-plugin-v2-details-for-given-pluginid.md) |

Last updated 3 minutes ago

Was this helpful?