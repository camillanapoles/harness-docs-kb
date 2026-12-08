---
title: "registry-v3-filters"
path: /artifact-registry/api-reference/registry-v3-filters.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### List FiltersDirect link to heading(get-v3-filters)

get

List filter definitions available for the requested `resource_type` \(REGISTRY, PACKAGE, or VERSION\).

Filters returned depend on the scope inferred from the supplied identifiers \(ACCOUNT / ORG / PROJECT\). For PACKAGE and VERSION resource types, if `package_type` is provided the response is augmented with type-specific filters \(e.g. Docker, Maven, npm\). `package_type` is ignored when `resource_type=REGISTRY`.

Query parameters

account\_identifier string Required

Unique identifier for the Harness account.

org\_identifier string Optional

Unique identifier for the organization within the account.

Example: `default` or `engineering_org`

project\_identifier string Optional

Unique identifier for the project within the organization.

Example: `my_project` or `frontend_services`

resource\_type string · enum Required

Resource type whose filter definitions are requested by
`GET /filters?resource_type=...`.

Possible values:

package\_type string Optional

Filter by package type

filter\_id string Optional

Optional filter identifier. When provided, returns only the
filter definition matching this id.

search\_term string Optional

Search term for filtering results.

Example: `search_term=prod` might match keys like "production", "prod-env", etc.

Responses

200

response for list filters

application/json

Response body for a list filters query. Contains a single merged
list of filter definitions — static filters \(from configuration\)
followed by dynamic metadata filters \(one per user-defined
metadata key, identified by `metadata.<key>`\). The list is
capped server-side \(currently at 100 dynamic entries\) and is not
paginated; `search_term` narrows both static and dynamic
entries.

default

Error response.

get/v3/filters

```
GET /api/v3/filters?account_identifier=text&resource_type=REGISTRY HTTP/1.1
Accept: */*
```
```
{
 "filters": [
  {
   "conditionFields": {
    "CONTAINS": "registryName"
   },
   "conditions": [
    "EQ"
   ],
   "dataType": "string",
   "field": "text",
   "id": "text",
   "inputType": "text",
   "label": "text",
   "supportsOptions": true
  }
 ]
}
```
### List Filter OptionsDirect link to heading(get-v3-filters-options)

List the selectable values for a single filter identified by `filter_id`. Same authorization and scoping semantics as `GET /filters`. `package_type` is only meaningful for filters on PACKAGE and VERSION resources and is ignored otherwise; `search_term` narrows the returned options in place of pagination.

filter\_id string Required

Identifier of the filter whose selectable options should be
returned. Matches `FilterDefinitionV3.id` from
`GET /filters`, including namespaced ids for dynamic filters
\(e.g. `metadata.env`\).

option\_values string\[\]Optional

Optional list of option values. When provided, returns only the
options whose values match one of the supplied values.

response for list filter options

Response body for `GET /filters/options`. Returns the set of
selectable values for a single filter. The list is bounded
server-side; `search_term` narrows it in place of pagination.

get/v3/filters/options

```
GET /api/v3/filters/options?account_identifier=text&resource_type=REGISTRY&filter_id=text HTTP/1.1
Accept: */*
```
```
{
 "options": [
  {
   "label": "text",
   "value": "text"
  }
 ]
}
```
| [Previous Registry V3 Tree View](../../artifact-registry/api-reference/registry-v3-tree-view.md) | [Next Registry V3 Saved Filters](../../artifact-registry/api-reference/registry-v3-saved-filters.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

V3 filter catalogue endpoints