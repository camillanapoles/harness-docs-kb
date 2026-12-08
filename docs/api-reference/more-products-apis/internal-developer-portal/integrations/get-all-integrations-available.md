---
title: "get-all-integrations-available"
path: /api-reference/more-products-apis/internal-developer-portal/integrations/get-all-integrations-available.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get all integrations available

get

Authorizations

Path parameters

integration string Required

Integration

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

Response for all integrations available

application/json

get/v1/integrations/\{integration\}

```
GET /v1/integrations/{integration} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 {
  "response": {
   "type": "git"
  }
 }
]
```
| [Previous Integrations](../../../../api-reference/more-products-apis/internal-developer-portal/integrations.md) | [Next Create integration](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/create-integration.md) |

Last updated 3 minutes ago

Was this helpful?