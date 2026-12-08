---
title: "fetch-cd-entities-as-idp-entities-for-import"
path: /api-reference/more-products-apis/internal-developer-portal/onboarding-v2/fetch-cd-entities-as-idp-entities-for-import.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Fetch CD entities as IDP entities for import

post

Authorizations

Query parameters

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 Optional

Pagination: Number of items to return

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Response for onboarding CD entities fetch

application/json

organizations\_count integer · int32 Required

projects\_count integer · int32 Required

services\_count integer · int32 Required

post/v2/onboarding/cd-entities-fetch

```
POST /v2/onboarding/cd-entities-fetch HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 59

{
 "filter_options": {
  "organization": "text",
  "project": "text"
 }
}
```
```
{
 "organizations_count": 1,
 "projects_count": 1,
 "services_count": 1,
 "entities": [
  {
   "harness_absolute_identifier": "text",
   "harness_type": "text",
   "name": "text",
   "domain": "text",
   "system": "text",
   "owner": "text",
   "type": "text"
  }
 ]
}
```
| [Previous Get CD entities count](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-v2/get-cd-entities-count.md) | [Next Generate YAML Definition for IDP](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-v2/generate-yaml-definition-for-idp.md) |

Last updated 2 minutes ago

Was this helpful?