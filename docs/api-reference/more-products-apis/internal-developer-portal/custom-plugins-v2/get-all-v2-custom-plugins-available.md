---
title: "get-all-v2-custom-plugins-available"
path: /api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/get-all-v2-custom-plugins-available.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get all V2 Custom Plugins available

get

Authorizations

Query parameters

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 Optional

Pagination: Number of items to return

sort string Optional

Parameter on the basis of which sorting is done.

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

List of Custom Plugins V2 response body

application/json

identifier string Optional

name string Optional

description string Optional

icon string Optional

file\_url string Optional

created\_by string Optional

created\_at number Optional

updated\_at number Optional

get/v2/custom-plugins

```
GET /v2/custom-plugins HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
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
]
```
| [Previous Custom Plugins V2](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2.md) | [Next Create V2 Custom Plugin](../../../../api-reference/more-products-apis/internal-developer-portal/custom-plugins-v2/create-v2-custom-plugin.md) |

Last updated 3 minutes ago

Was this helpful?