---
title: "submit-a-bulk-field-update-on-catalog-entities"
path: /api-reference/more-products-apis/internal-developer-portal/entities/submit-a-bulk-field-update-on-catalog-entities.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Submit an asynchronous bulk field update. Selects catalog entities by either a filter or a list of entityRefs and updates a single allowlisted field \(given as key/value, e.g. key "owner", value "group:account/TeamA"\) on every entity the caller is permitted to edit. Validation and edit-permission are checked synchronously; the mutation is processed asynchronously. Returns an operationId to poll for status.

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Selects catalog entities by EITHER a filter OR a list of entityRefs \(exactly one must be provided\) and updates one or more allowlisted fields \(each given as key/value\) on all permitted matching entities.

entityRefs string\[\]Optional

Fully qualified entity refs, e.g. "component:account/svcA".

Responses

202

Async bulk field update accepted

application/json

Returned on submit; carries the operationId to poll for status.

operationId string Optional

Identifier of the async bulk update operation. Poll GET .../bulk-field-update/\{operationId\}.

status string Optional

Initial status of the operation, e.g. QUEUED.

matched integer · int32 Optional

Number of entities matched \(computed synchronously at submit\).

permitted integer · int32 Optional

Number of matched entities the caller had edit permission on \(computed synchronously at submit\).

post/v1/entities/bulk-field-update

```
POST /v1/entities/bulk-field-update HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 197

{
 "filter": {
  "kind": "text",
  "type": "text",
  "owners": [
   "text"
  ],
  "tags": [
   "text"
  ],
  "lifecycle": [
   "text"
  ],
  "scopes": [
   "text"
  ]
 },
 "entityRefs": [
  "text"
 ],
 "properties": [
  {
   "key": "text",
   "value": "text",
   "mode": "REPLACE"
  }
 ]
}
```
```
{
 "operationId": "text",
 "status": "text",
 "matched": 1,
 "permitted": 1
}
```
| [Previous Resolve API Definition](../../../../api-reference/more-products-apis/internal-developer-portal/entities/resolve-api-definition.md) | [Next Sync API Endpoints](../../../../api-reference/more-products-apis/internal-developer-portal/entities/sync-api-endpoints.md) |

Last updated 3 minutes ago

Was this helpful?