---
title: "sync-backstage-entities-as-harness-entities-for-given-account"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-harness/sync-backstage-entities-as-harness-entities-for-given-account.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Syncs Backstage Entities as Harness Entities for given account

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for backstage harness entities sync

application/json

status string Required

post/v1/backstage-harness/sync/for-account

```
POST /v1/backstage-harness/sync/for-account HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "status": "text"
}
```
| [Previous Sync Backstage Entities as Harness Entities for all IDP enabled accounts](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-harness/sync-backstage-entities-as-harness-entities-for-all-idp-enabled-accounts.md) | [Next Sync Backstage entity as Harness entity for given account and entity with specified action and sync mode](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-harness/sync-backstage-entity-as-harness-entity-for-given-account-and-entity-with-specified-action-and-sync.md) |

Last updated 2 minutes ago

Was this helpful?