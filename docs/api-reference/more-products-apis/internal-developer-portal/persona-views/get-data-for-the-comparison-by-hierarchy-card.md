---
title: "get-data-for-the-comparison-by-hierarchy-card"
path: /api-reference/more-products-apis/internal-developer-portal/persona-views/get-data-for-the-comparison-by-hierarchy-card.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Returns one row per hierarchy node at the requested `scope`. With `scope=ORG` the rows are every Org in the account; with `scope=PROJECT` the rows are every Project in the account. Each row carries values for the requested aggregation rules and Gold/Silver/Bronze scorecard compliance counts.

post

Authorizations

Path parameters

persona-view-id string Required

Identifier of the persona view that contains the card \(e.g. \`leadership\`\).

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Inputs for the Comparison by Hierarchy card. `scope` picks the level of hierarchy node to list as rows.

scope string · enum Required Possible values:

aggregation\_rule\_ids string\[\]Optional

Ordered list of aggregation rule identifiers, one per numeric column to display. If omitted or empty, defaults to the first 5 aggregation rules of the account by createdAt ASC. Order in the response `columns` matches the request order.

Responses

200

Data rows for the Comparison by Hierarchy card

application/json

400

Invalid request \(e.g. missing scope or unknown aggregation\_rule\_ids\)

404

Persona view not found, or card not configured on the persona view

post/v1/persona-views/\{persona-view-id\}/cards/comparison-by-hierarchy

```
POST /v1/persona-views/{persona-view-id}/cards/comparison-by-hierarchy HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 47

{
 "scope": "ORG",
 "aggregation_rule_ids": [
  "text"
 ]
}
```
```
{
 "columns": [
  {
   "id": "text",
   "name": "text"
  }
 ],
 "rows": [
  {
   "node": {
    "identifier": "text",
    "name": "text",
    "type": "ORG"
   },
   "values": {
    "ANY_ADDITIONAL_PROPERTY": 1
   },
   "scorecard_compliance": {
    "gold": 1,
    "silver": 1,
    "bronze": 1
   }
  }
 ]
}
```
| [Previous Delete a persona view](../../../../api-reference/more-products-apis/internal-developer-portal/persona-views/delete-a-persona-view.md) | [Next Get persona views for current user](../../../../api-reference/more-products-apis/internal-developer-portal/persona-views/get-persona-views-for-current-user.md) |

Last updated 3 minutes ago

Was this helpful?