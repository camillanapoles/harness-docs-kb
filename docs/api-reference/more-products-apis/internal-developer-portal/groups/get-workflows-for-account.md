---
title: "get-workflows-for-account"
path: /api-reference/more-products-apis/internal-developer-portal/groups/get-workflows-for-account.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Query parameters

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 Optional

Pagination: Number of items to return

projectIdentifier string Optional

Project identifier

orgIdentifier string Optional

Organization identifier

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/groups/workflows

```
GET /v1/groups/workflows HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "workflows": [
  {
   "name": "text",
   "description": "text",
   "kind": "text",
   "owner": "text",
   "uid": "text",
   "title": "text",
   "type": "text",
   "icon": "text"
  }
 ]
}
```
| [Previous Update Groups](../../../../api-reference/more-products-apis/internal-developer-portal/groups/update-groups.md) | [Next Harness Data Points](../../../../api-reference/more-products-apis/internal-developer-portal/harness-data-points.md) |

Last updated 3 minutes ago

Was this helpful?