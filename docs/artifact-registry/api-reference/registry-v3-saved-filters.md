---
title: "registry-v3-saved-filters"
path: /artifact-registry/api-reference/registry-v3-saved-filters.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### List saved filtersDirect link to heading(get-v3-saved-filters)

get

Lists the caller's filters and shared filters at the exact requested scope. Ancestor scopes are not included. Supported sort fields are name, createdAt, and updatedAt; the default is updatedAt:desc.

Query parameters

account\_identifier string Required

Unique identifier for the Harness account.

org\_identifier string Optional

Unique identifier for the organization within the account.

Example: `default` or `engineering_org`

project\_identifier string Optional

Unique identifier for the project within the organization.

Example: `my_project` or `frontend_services`

table\_name string Optional

Return saved filters for this UI table identifier.

Pattern: `^[A-Z][A-Z0-9_]{0,63}$`

search\_term string Optional

Search term for filtering results.

Example: `search_term=prod` might match keys like "production", "prod-env", etc.

owner string · enum Optional

Ownership filter. `all` returns the caller's filters and filters shared with the caller;
`me` returns only filters owned by the caller.

Default: `all`Possible values:

shared boolean Optional

Filter by whether the saved filter is shared.

page integer · int64 Optional

The page number for pagination \(0-indexed\).

Used to navigate through large result sets. Combined with `size` parameter
to control which subset of results to return.

Example: `page=0` returns the first page, `page=1` returns the second page

Default: `0`

size integer · int64 · min: 1 · max: 100 Optional

The number of items to return per page.

Controls the page size for paginated results.

Example: `size=50` returns up to 50 items per page

Default: `20`

sort string Optional

The sort for the results.
Accepted pattern: `sort_field:sort_order` where sort\_field is the field name
and sort\_order is either `asc` or `desc`.

Examples: `name:asc`, `modifiedAt:desc`

Responses

200

Paginated saved filters visible to the caller.

application/json

Pagination metadata.
- `page` selects which page of results to return \(0 = first page\).
- `size` controls how many items are returned per page.
- `hasMore` is true if more results exist after this page.

hasMore boolean Required

True if more results exist after this page.

Example: `true`

page integer · int64 Required

The current page \(0-indexed\)

Example: `0`

size integer · int64 Required

Number of items per page

Example: `20`

default

Error response.

get/v3/saved-filters

```
GET /api/v3/saved-filters?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "hasMore": true,
 "page": 0,
 "size": 20,
 "items": [
  {
   "createdAt": 1736360000123,
   "createdBy": {
    "display_name": "text",
    "email": "text",
    "type": "text",
    "uid": "text"
   },
   "id": "123e4567-e89b-12d3-a456-426614174000",
   "name": "text",
   "query": "text",
   "scope": {
    "accountIdentifier": "text",
    "orgIdentifier": "text",
    "projectIdentifier": "text"
   },
   "shared": false,
   "tableName": "text",
   "updatedAt": 1736360000123,
   "updatedBy": {
    "display_name": "text",
    "email": "text",
    "type": "text",
    "uid": "text"
   }
  }
 ]
}
```
### Create a saved filterDirect link to heading(post-v3-saved-filters)

post

Creates a saved filter owned by the authenticated principal at the exact requested scope.

Body

Mutable saved filter fields. On update, tableName must match the existing filter.

name string · min: 1 · max: 100 Required

query string · min: 1 · max: 4096 Required

Opaque UI search string. No filter grammar validation is applied.

Whether other users who can view this exact scope may read the filter.

Default: `false`

tableName string Required

Flexible UPPER\_SNAKE\_CASE UI table identifier. Examples include REGISTRY\_LIST,
PACKAGE\_LIST, VERSION\_LIST, PACKAGE\_VERSION\_LIST, FILE\_LIST, LIFECYCLE\_RULE\_LIST,
LIFECYCLE\_RULE\_EXECUTION\_LIST, LIFECYCLE\_RULE\_EXECUTION\_ITEM\_LIST, VIOLATION\_SCAN\_LIST,
and VIOLATION\_SCAN\_EXEMPTION\_LIST. New table identifiers do not require an API change.

201

Saved filter details.

409

A filter with this name already exists for the owner and table at this scope.

post/v3/saved-filters

```
POST /api/v3/saved-filters?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 64

{
 "name": "text",
 "query": "text",
 "shared": false,
 "tableName": "text"
}
```
```
{
 "data": {
  "createdAt": 1736360000123,
  "createdBy": {
   "display_name": "text",
   "email": "text",
   "type": "text",
   "uid": "text"
  },
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "name": "text",
  "query": "text",
  "scope": {
   "accountIdentifier": "text",
   "orgIdentifier": "text",
   "projectIdentifier": "text"
  },
  "shared": false,
  "tableName": "text",
  "updatedAt": 1736360000123,
  "updatedBy": {
   "display_name": "text",
   "email": "text",
   "type": "text",
   "uid": "text"
  }
 }
}
```
### Get a saved filterDirect link to heading(get-v3-saved-filters-id)

Gets a visible saved filter using its stored scope; only account\_identifier is required.

Path parameters

id string Required

The saved filter id \(UUID\). A malformed UUID returns 400.

get/v3/saved-filters/\{id\}

```
GET /api/v3/saved-filters/{id}?account_identifier=text HTTP/1.1
Accept: */*
```
### Update a saved filterDirect link to heading(put-v3-saved-filters-id)

put

Replaces a saved filter using its stored scope. Only its owner may update it; tableName is immutable.

put/v3/saved-filters/\{id\}

```
PUT /api/v3/saved-filters/{id}?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 64

### Delete a saved filterDirect link to heading(delete-v3-saved-filters-id)

delete

Hard-deletes a saved filter using its stored scope. Only its owner may delete it.

204

Saved filter deleted successfully.

```
No content
```
delete/v3/saved-filters/\{id\}

```
DELETE /api/v3/saved-filters/{id}?account_identifier=text HTTP/1.1
Accept: */*
```
| [Previous Registry V3 Filters](../../artifact-registry/api-reference/registry-v3-filters.md) | [Next Registry V3 Signing Keys](../../artifact-registry/api-reference/registry-v3-signing-keys.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

V3 saved UI table filter endpoints