---
title: "sync-backstage-entity-as-harness-entity-for-given-account-and-entity-with-specified-action-and-sync"
path: /api-reference/more-products-apis/internal-developer-portal/backstage-harness/sync-backstage-entity-as-harness-entity-for-given-account-and-entity-with-specified-action-and-sync.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Sync Backstage entity as Harness entity for given account and entity with specified action and sync mode

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

identifier string Required

type string · enum Required Possible values:

action string · enum Required Possible values:

sync\_mode string · enum Required Possible values:

Responses

200

Response for backstage harness entities sync

application/json

status string Required

post/v1/backstage-harness/sync/for-entity

```
POST /v1/backstage-harness/sync/for-entity HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 126

{
 "identifier": "text",
 "type": "ENTITY",
 "action": "create",
 "sync_mode": "sync",
 "user": {
  "uuid": "text",
  "name": "text",
  "email": "text"
 }
}
```
```
{
 "status": "text"
}
```
| [Previous Sync Backstage Entities as Harness Entities for given account](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-harness/sync-backstage-entities-as-harness-entities-for-given-account.md) | [Next Backstage Permissions](../../../../api-reference/more-products-apis/internal-developer-portal/backstage-permissions.md) |

Last updated 2 minutes ago

Was this helpful?