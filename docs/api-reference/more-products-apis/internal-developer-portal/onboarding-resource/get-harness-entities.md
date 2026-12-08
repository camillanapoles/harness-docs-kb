---
title: "get-harness-entities"
path: /api-reference/more-products-apis/internal-developer-portal/onboarding-resource/get-harness-entities.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Harness Entities

get

Authorizations

Query parameters

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 Optional

Pagination: Number of items to return

sort string Optional

Parameter on the basis of which sorting is done.

order string Optional

Order on the basis of which sorting is done.

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

project\_to\_filter string Optional

This would be used to filter resources having attributes matching the project filter.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for harness entities mapping with backstage entities

application/json

get/v1/onboarding/harness-entities

```
GET /v1/onboarding/harness-entities HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "harness_backstage_entities": [
  {
   "name": "text",
   "system": "text",
   "owner": "text",
   "type": "text",
   "identifier": "text",
   "entity_type": "text"
  }
 ]
}
```
| [Previous Onboarding Resource](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-resource.md) | [Next Get Harness Entities Count](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-resource/get-harness-entities-count.md) |

Last updated 2 minutes ago

Was this helpful?