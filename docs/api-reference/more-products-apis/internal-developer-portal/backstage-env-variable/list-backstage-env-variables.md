---
title: "list-backstage-env-variables"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/list-backstage-env-variables.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get all backsage env variables mapping for a given account

get

Authorizations

Query parameters

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 Optional

Pagination: Number of items to return

sort string Optional

Parameter on the basis of which sorting is done.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

get/v1/backstage-env-variables

```
GET /v1/backstage-env-variables HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 {
  "env_variable": {
   "identifier": "text",
   "env_name": "text",
   "created": 1,
   "updated": 1,
   "type": "Config"
  }
 }
]
```
| [Previous Updates a backstage env variable](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/updates-a-backstage-env-variable.md) | [Next Reload backstage env variables](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-env-variable/reload-backstage-env-variables.md) |

Last updated 2 minutes ago

Was this helpful?