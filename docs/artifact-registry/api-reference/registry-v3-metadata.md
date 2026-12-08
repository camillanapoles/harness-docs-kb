---
title: "registry-v3-metadata"
path: /artifact-registry/api-reference/registry-v3-metadata.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Delete MetadataDirect link to heading(delete-v3-metadata-id)

delete

Delete metadata key-value pairs by ID of metadata

Path parameters

id string Required

Query parameters

account\_identifier string Required

Unique identifier for the Harness account.

Responses

200

Metadata deleted successfully

```
No content
```
default

Error response.

application/json

delete/v3/metadata/\{id\}

```
DELETE /api/v3/metadata/{id}?account_identifier=text HTTP/1.1
Accept: */*
```
### Get Metadata KeysDirect link to heading(get-v3-metadata-keys)

get

Retrieve a paginated list of all available metadata keys.

org\_identifier string Optional

Unique identifier for the organization within the account.

Example: `default` or `engineering_org`

project\_identifier string Optional

Unique identifier for the project within the organization.

Example: `my_project` or `frontend_services`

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

search\_term string Optional

Search term for filtering results.

Example: `search_term=prod` might match keys like "production", "prod-env", etc.

Response contains metadata keys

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

items string\[\]Required

A unique metadata key name

get/v3/metadata/keys

```
GET /api/v3/metadata/keys?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "hasMore": true,
 "page": 0,
 "size": 20,
 "items": [
  "text"
 ]
}
```
### Get Metadata ValuesDirect link to heading(get-v3-metadata-values)

Retrieve all possible values for a specific metadata key.

key string Required

The metadata key for which to retrieve all possible values.
This parameter is used to filter metadata values by a specific key name.

Examples: `environment`, `team`, `version_type`, `build_number`

Response containing all possible values for a specific metadata key

A unique value for the specified metadata key

get/v3/metadata/values

```
GET /api/v3/metadata/values?account_identifier=text&key=text HTTP/1.1
Accept: */*
```
| [Previous Registry V3 Files](../../artifact-registry/api-reference/registry-v3-files.md) | [Next Registry V3 Firewall](../../artifact-registry/api-reference/registry-v3-firewall.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

V3 metadata endpoints