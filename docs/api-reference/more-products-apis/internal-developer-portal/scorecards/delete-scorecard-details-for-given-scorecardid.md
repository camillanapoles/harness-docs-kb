---
title: "delete-scorecard-details-for-given-scorecardid"
path: /api-reference/more-products-apis/internal-developer-portal/scorecards/delete-scorecard-details-for-given-scorecardid.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Delete scorecard details for given scorecardId

delete

Authorizations

Path parameters

scorecard-id string Required

Scorecard Identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

204

```
No content
```
delete/v1/scorecards/\{scorecard-id\}

```
DELETE /v1/scorecards/{scorecard-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Update scorecard details for given scorecardId](../../../../api-reference/more-products-apis/internal-developer-portal/scorecards/update-scorecard-details-for-given-scorecardid.md) | [Next Get all entity facets for given kind](../../../../api-reference/more-products-apis/internal-developer-portal/scorecards/get-all-entity-facets-for-given-kind.md) |

Last updated 0 minutes ago

Was this helpful?