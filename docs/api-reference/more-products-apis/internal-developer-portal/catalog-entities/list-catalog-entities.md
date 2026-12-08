---
title: "list-catalog-entities"
path: /api-reference/more-products-apis/internal-developer-portal/catalog-entities/list-catalog-entities.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lists entities across catalog entity types, ordered by when they were last updated — newest first unless sort\_order says otherwise. The query service has no UNION, so each type is queried separately and the results are merged here; paging is therefore cursor based. Pass nextPageToken or previousPageToken from the previous response as pageToken to move forward or back — each token carries its own direction. Jumping to an arbitrary page is not supported. A pageToken is only valid with the same filters and sort order it was issued for. Multi-value filters match ANY of their values, and different filters are ANDed. A type that does not have a filtered field cannot match it and is left out. totalCount and countsByType are only returned on the first page \(no pageToken\); the UI should keep them across Prev/Next.

get

Authorizations

Query parameters

entity\_type string\[\]Optional

Full entity type ids as returned by /v1/catalog-types \(e.g. glossary:service\). Repeat the parameter for several. Every catalog type of the account when omitted.

name string · max: 200 Optional

Case-insensitive match on the entity name. The term is split on whitespace and - \_ . : / into at most 10 tokens \(only the first 100 characters are used\); every token must appear in the name, in the order given, with any text between them. For example, pay api matches payment-api-service but api payment does not.

lifecycle string\[\]Optional

Only entities with any of these lifecycles. Repeat the parameter for several.

tag string\[\]Optional

Only entities carrying any of these tags. Repeat the parameter for several.

integration\_type string\[\]Optional

Only entities seeded by any of these integration types \(e.g. cd, github\), as listed by /v1/catalog-types/filters. Repeat the parameter for several. Narrows entity\_type to the types the integrations seed; when nothing is left the page is empty.

team string\[\]Optional

Only entities owned by any of these teams, given as the entity ids of glossary:team entities. Repeat the parameter for several \(at most 100\). Types with no ownership relationship to a team are left out.

last\_updated\_after integer · int64 Optional

Only entities last updated strictly after this time, in epoch milliseconds. Entities with no last-updated time never match it.

last\_updated\_before integer · int64 Optional

Only entities last updated strictly before this time, in epoch milliseconds. Use it to find stale entities. Entities with no last-updated time never match it.

sort\_order string Optional

Direction of the sort key \(last updated\): DESC, the default, is newest first and ASC is oldest first. A pageToken is only valid for the sort order it was issued for, since a position in the list means nothing once the list is turned round, so changing this returns to the first page.

Default: `DESC`

limit integer · int32 · min: 1 · max: 100 Optional Default: `50`

pageToken string Optional

Opaque token from a previous response. Absent for the first page.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

One page of entities.

application/json

totalCount integer · int64 Optional

Entities matching the filters across all listed types. Only on the first page \(no pageToken\).

offset integer · int64 Optional

Position of the first entity of this page in the merged list, for rendering a label such as 51-100 of 1240. It cannot be used to query; paging is cursor based.

limit integer · int32 Optional

Entities per page the request was served with.

nextPageToken string Optional

Absent when there is no page after this one.

previousPageToken string Optional

Absent when this is the first page.

400

A bad limit or sort\_order, an entity type that cannot be listed, or a pageToken that is invalid or belongs to other filters or another sort order.

403

The caller lacks the idp\_catalog\_view permission.

404

A requested entity type is not a catalog type of the account.

502

The UDP schema service or the query service is unavailable or not configured.

get/v1/catalog/entities

```
GET /v1/catalog/entities HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "entities": [
  {
   "type": "text",
   "identifier": "text",
   "name": "text",
   "lifecycle": "text",
   "createdAt": 1,
   "updatedAt": 1,
   "iconUrl": "text",
   "entityId": "text",
   "description": "text",
   "tags": [
    "text"
   ],
   "ownedBy": "text",
   "owner": "text",
   "ownerId": "text",
   "catalogVisible": true,
   "uniqueId": "text",
   "accountIdentifier": "text",
   "orgIdentifier": "text",
   "projectIdentifier": "text",
   "contextId": "text",
   "context": {
    "ANY_ADDITIONAL_PROPERTY": {}
   }
  }
 ],
 "totalCount": 1,
 "countsByType": {
  "ANY_ADDITIONAL_PROPERTY": 1
 },
 "offset": 1,
 "limit": 1,
 "nextPageToken": "text",
 "previousPageToken": "text"
}
```
| [Previous Catalog metrics](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-entities/catalog-metrics.md) | [Next Catalog Filters](../../../../api-reference/more-products-apis/internal-developer-portal/catalog-filters.md) |

Last updated 3 minutes ago

Was this helpful?