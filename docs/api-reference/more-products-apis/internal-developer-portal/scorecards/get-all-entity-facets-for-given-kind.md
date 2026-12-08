---
title: "get-all-entity-facets-for-given-kind"
path: /api-reference/more-products-apis/internal-developer-portal/scorecards/get-all-entity-facets-for-given-kind.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get all entity facets for given kind

get

Authorizations

Query parameters

kind string Required

This is used to filter backstage catalog entity facets by kind

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

List of Entity Filters response body

application/json

Entity Filters Response Body

filter string Optional

values object Optional

get/v1/entity-facets

```
GET /v1/entity-facets?kind=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 {
  "filter": "text",
  "values": {}
 }
]
```
| [Previous Delete scorecard details for given scorecardId](../../../../api-reference/more-products-apis/internal-developer-portal/scorecards/delete-scorecard-details-for-given-scorecardid.md) | [Next Get scorecard stats for given scorecardId](../../../../api-reference/more-products-apis/internal-developer-portal/scorecards/get-scorecard-stats-for-given-scorecardid.md) |

Last updated 2 minutes ago

Was this helpful?