---
title: "sync-api-endpoints"
path: /api-reference/more-products-apis/internal-developer-portal/entities/sync-api-endpoints.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Live-fetch the OpenAPI spec for an API entity from its source and re-extract endpoints, refreshing metadata.apis.

post

Authorizations

Path parameters

scope string Required

Scope

kind string Required

Kind

identifier string Required

Identifier

Query parameters

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

API endpoint sync response body

application/json

API Endpoint Sync Response

changed boolean Required

True if metadata.apis was updated; false if the freshly-fetched content was byte-identical to what was already stored.

endpoints\_extracted integer · int32 Required

Number of endpoints extracted after the sync.

warnings string\[\]Optional

Non-fatal warnings surfaced during a successful extraction, if any \(e.g. the spec was truncated to the endpoint limit, servers with asymmetric base paths, a duplicate endpoint key, or a server URL template variable with no default value\). Present only when there are warnings. A non-empty list does not by itself indicate an incomplete extraction — most warnings are benign.

400

Bad Request - non-API kind, or the API endpoint extraction feature is not enabled for this account

403

Forbidden - missing edit permission on the entity

404

Entity not found

409

Conflict - a sync is already in progress for this entity

500

Internal Server Error - failed to fetch or parse the API spec

post/v1/entities/\{scope\}/\{kind\}/\{identifier\}/sync-api-endpoints

```
POST /v1/entities/{scope}/{kind}/{identifier}/sync-api-endpoints HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "changed": true,
 "endpoints_extracted": 1,
 "warnings": [
  "text"
 ]
}
```
| [Previous Submit a bulk field update on catalog entities](../../../../api-reference/more-products-apis/internal-developer-portal/entities/submit-a-bulk-field-update-on-catalog-entities.md) | [Next Sync Catalog Entites as Harness Entities](../../../../api-reference/more-products-apis/internal-developer-portal/entities/sync-catalog-entites-as-harness-entities.md) |

Last updated 3 minutes ago

Was this helpful?