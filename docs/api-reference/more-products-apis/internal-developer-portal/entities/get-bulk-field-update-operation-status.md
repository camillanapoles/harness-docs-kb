---
title: "get-bulk-field-update-operation-status"
path: /api-reference/more-products-apis/internal-developer-portal/entities/get-bulk-field-update-operation-status.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get the status and result of a previously submitted bulk field update operation.

get

Authorizations

Path parameters

operation-id string Required

The operationId returned when the bulk update was submitted.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Status and result of a bulk field update operation

application/json

Current status and result of an async bulk field update operation.

operationId string Optional

status string Optional

One of QUEUED, PROCESSING, SUCCESS, PARTIAL\_SUCCESS, FAILED, DEAD\_LETTER.

matched integer · int32 Optional

permitted integer · int32 Optional

updated integer · int32 Optional

Number of entities actually updated.

errorMessage string Optional

Top-level error message when the whole operation failed.

get/v1/entities/bulk-field-update/\{operation-id\}

```
GET /v1/entities/bulk-field-update/{operation-id} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "operationId": "text",
 "status": "text",
 "matched": 1,
 "permitted": 1,
 "updated": 1,
 "skipped": [
  {
   "entityRef": "text",
   "reason": "text"
  }
 ],
 "errors": [
  {
   "entityRef": "text",
   "errorMessage": "text"
  }
 ],
 "errorMessage": "text"
}
```
| [Previous Get paginated environments for a blueprint](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-paginated-environments-for-a-blueprint.md) | [Next Get entities by refs](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entities-by-refs.md) |

Last updated 2 minutes ago

Was this helpful?