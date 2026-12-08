---
title: "resolve-expressions-for-given-account-and-entity"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-harness/resolve-expressions-for-given-account-and-entity.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Resolve expressions for given account and entity

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Request for backstage harness resolve expressions

entity string Required

Responses

200

Response for backstage harness resolve expressions

application/json

post/v1/backstage-harness/resolve-expressions

```
POST /v1/backstage-harness/resolve-expressions HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 17

```
{
"entity": "text"
}
```
| [Previous Backstage Harness](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-harness.md) | [Next Sync Backstage Entities as Harness Entities for all IDP enabled accounts](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-harness/sync-backstage-entities-as-harness-entities-for-all-idp-enabled-accounts.md) |

Last updated 2 minutes ago

Was this helpful?