---
title: "get-workflow-execution-history"
path: /api-reference/more-products-apis/internal-developer-portal/entities/get-workflow-execution-history.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Returns paginated, filtered and sorted workflow execution history for the given account.

post

Authorizations

Query parameters

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 Optional

Pagination: Number of items to return

sort string Optional

Parameter on the basis of which sorting is done.

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

my\_executions boolean Optional

Filter executions by the user.

Default: `false`

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

entity\_refs string\[\]Optional

status string\[\]Optional

start integer · int64 Optional

end integer · int64 Optional

Responses

200

List of workflow execution history response body

application/json

workflow\_name string Optional

execution\_id string Optional

executed\_at integer · int64 Optional

executed\_by string Optional

scope string Optional

source string Optional

branch\_name string Optional

post/v1/workflow-executions/history

```
POST /v1/workflow-executions/history HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 60

{
 "entity_refs": [
  "text"
 ],
 "status": [
  "text"
 ],
 "start": 1,
 "end": 1
}
```
```
[
 {
  "workflow_name": "text",
  "execution_id": "text",
  "status": "text",
  "executed_at": 1,
  "executed_by": "text",
  "scope": "text",
  "source": "text",
  "branch_name": "text"
 }
]
```
| [Previous Get Entities Json Schema](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entities-json-schema.md) | [Next Import an Entity](../../../../api-reference/more-products-apis/internal-developer-portal/entities/import-an-entity.md) |

Last updated 3 minutes ago

Was this helpful?