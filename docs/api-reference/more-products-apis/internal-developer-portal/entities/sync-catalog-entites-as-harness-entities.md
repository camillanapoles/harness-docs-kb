---
title: "sync-catalog-entites-as-harness-entities"
path: /api-reference/more-products-apis/internal-developer-portal/entities/sync-catalog-entites-as-harness-entities.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Authorizations

Path parameters

option string Required

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

identifier string Required

action string · enum Required Possible values:

Responses

200

Response for backstage harness entities sync

application/json

status string Required

post/v1/entities/sync/\{option\}

```
POST /v1/entities/sync/{option} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 39

{
 "identifier": "text",
 "action": "create"
}
```
```
{
 "status": "text"
}
```
| [Previous Sync API Endpoints](../../../../api-reference/more-products-apis/internal-developer-portal/entities/sync-api-endpoints.md) | [Next Update GitMetadata for Remote Entities](../../../../api-reference/more-products-apis/internal-developer-portal/entities/update-gitmetadata-for-remote-entities.md) |

Last updated 3 minutes ago

Was this helpful?