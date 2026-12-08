---
title: "registry-v3-principals"
path: /artifact-registry/api-reference/registry-v3-principals.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### List PrincipalsDirect link to heading(get-v3-principals)

get

Lists Principals

Query parameters

account\_identifier string Required

Unique identifier for the Harness account.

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

principal\_type string · enum Optional

filter by principal type

Possible values:

Responses

200

response for list principal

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

get/v3/principals

```
GET /api/v3/principals?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "hasMore": true,
 "page": 0,
 "size": 20,
 "items": []
}
```
| [Previous Spaces](../../artifact-registry/api-reference/spaces.md) | [Next Models](../../artifact-registry/api-reference/models.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.