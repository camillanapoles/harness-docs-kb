---
title: "registry-v3-packages"
path: /artifact-registry/api-reference/registry-v3-packages.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### List PackagesDirect link to heading(get-v3-packages)

get

Lists Packages

Query parameters

account\_identifier string Required

Unique identifier for the Harness account.

org\_identifier string Optional

Unique identifier for the organization within the account.

Example: `default` or `engineering_org`

project\_identifier string Optional

Unique identifier for the project within the organization.

Example: `my_project` or `frontend_services`

registry\_ids string · uuid\[\]Optional

Unique id for the registry.
Note: This parameter should have one id if package query param is provided

Example: `["12345678-1234-1234-1234-123456789012","aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"]`

metadata string\[\]Optional

Filter by metadata using key:value format

package\_kind string Optional

refers to package kind which is being used in huggingface packages for model, dataset and terraform packages for module, provider

Example: `model`

package\_types string\[\]Optional

Registry Package Type

deleted string · enum Optional Default: `exclude`Possible values:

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

search\_term string Optional

Search term for filtering results.

Example: `search_term=prod` might match keys like "production", "prod-env", etc.

include\_meta boolean Optional

When `true`, include the `meta` object \(e.g. active/deleted counts\)
in the response.

Default: `false`

query string Optional

Filter expression in [AIP-160](https://google.aip.dev/160) syntax. Restrictions are joined with `AND`.
`OR` combines `=` restrictions on the same field \(`OR` binds tighter than `AND`\), and `NOT` or `-`
negates a restriction or a parenthesized `OR` group. Quote a value that contains spaces or any of
`=!<>:()[]{},'"\`, starts with `-` or `.`, ends with `.`, or is a keyword such as `AND`, `OR` or `NOT`.

A restriction on a field replaces the filter parameter of that field \(`registry_ids`, `package_types`,
`package_kind`, `deleted`\), and a `metadata.<key>` restriction replaces the `metadata` item of that key.
Bare text is rejected: use `search_term`.

| Field      | Values                                              | Operators                    |
| ---------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------ |
| `registryId`   | UUID                                               | `=` `!=`                     |
| `packageType`  | enum name                                            | `=` `!=`                     |
| `packageKind`  | `model`, `dataset`, `module`, `provider`                             | `=` `!=`                     |
| `deleted`    | `true` \(only deleted\), `false` \(not deleted\); `deleted = true OR deleted = false` lists both | `=` `!=` \(once\)                |
| `metadata.<key>` | string                                              | `=` `!=`, wildcards with `=` only, `:*`; no `OR` |

With `=` \(or `!=`\), a `*` at the start and/or end of a metadata value matches by prefix, suffix or
substring, case-insensitively: `metadata.team = "co*"`.

These restrictions are served from Postgres when the Elasticsearch read path is disabled for the
account: `registryId = <id>` \(or an `OR` group\), `packageType` with `=` or `!=`, `packageKind = <kind>`,
`deleted` and `metadata.<key> = "<value>"`, each field or key at most once. Any other
restriction is rejected with `400` in that case.

Example: `metadata.team = "core" AND (packageType = MAVEN OR packageType = NPM) AND deleted = true`

Responses

200

response for list package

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

get/v3/packages

```
GET /api/v3/packages?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "hasMore": true,
 "page": 0,
 "size": 20,
 "items": [
  {
   "deletedAt": 1736360000456,
   "deletedBy": {
    "display_name": "text",
    "email": "text",
    "type": "text",
    "uid": "text"
   },
   "id": "123e4567-e89b-12d3-a456-426614174000",
   "isPublic": true,
   "isQuarantined": true,
   "latestVersion": "text",
   "latestVersionArtifactKey": {
    "ANY_ADDITIONAL_PROPERTY": "anything"
   },
   "metadata": {
    "ANY_ADDITIONAL_PROPERTY": "anything"
   },
   "modifiedAt": 1736360000123,
   "modifiedBy": {
    "display_name": "text",
    "email": "text",
    "type": "text",
    "uid": "text"
   },
   "name": "text",
   "orgIdentifier": "text",
   "packageKind": "model",
   "packageType": "DOCKER",
   "projectIdentifier": "text",
   "quarantineReason": "text",
   "registryId": "123e4567-e89b-12d3-a456-426614174000",
   "registryName": "text"
  }
 ],
 "meta": {
  "activeCount": 95,
  "deletedCount": 5
 }
}
```
### Get Package MetadataDirect link to heading(get-v3-packages-id-metadata)

Retrieves all metadata for a package.

Path parameters

id string Required

Response containing all metadata entries for the requested entity

get/v3/packages/\{id\}/metadata

```
GET /api/v3/packages/{id}/metadata?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "data": [
  {
   "id": "123e4567-e89b-12d3-a456-426614174000",
   "key": "environment",
   "type": "MANUAL",
   "value": "production"
  }
 ]
}
```
### Upsert Package MetadataDirect link to heading(post-v3-packages-id-metadata)

post

Creates or overwrites metadata for a package.

Body

Request payload containing metadata key-value pairs to add or update.

post/v3/packages/\{id\}/metadata

```
POST /api/v3/packages/{id}/metadata?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 90

{
 "metadata": [
  {
   "key": "environment",
   "value": "production"
  },
  {
   "key": "team",
   "value": "backend"
  }
 ]
}
```
### Replace Package MetadataDirect link to heading(put-v3-packages-id-metadata)

put

Replaces all metadata for a package.

put/v3/packages/\{id\}/metadata

```go
PUT /api/v3/packages/{id}/metadata?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 90

### Rebuild the index for a packageDirect link to heading(post-v3-packages-rebuild-index)

Trigger an asynchronous rebuild of the package index for the given package. The rebuild runs in the background; this endpoint returns immediately once the request is accepted. Package index rebuild is package-type specific — registries whose package type does not maintain a rebuildable per-package index return 405.

Request to rebuild the package index for a single package

packageId string Required

UUID of the package to rebuild the index for

202

Package index rebuild request accepted for processing

```
No content
```go
405

Package index rebuild is not supported for this registry's package type.

post/v3/packages/rebuild-index

```
POST /api/v3/packages/rebuild-index?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 20

{
"packageId": "text"
}
```go
### Get statistics for multiple packagesDirect link to heading(post-v3-packages-stats)

Get statistics \(artifactsCount, size, downloadCount\) for a list of packages by their UUIDs.

Request input for fetching package statistics

packageIds string · uuid\[\] · max: 100 Required

List of package UUIDs to fetch statistics for

Response containing statistics for the requested packages

Response body containing package statistics

post/v3/packages/stats

```
POST /api/v3/packages/stats?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 55

{
"packageIds": [
"123e4567-e89b-12d3-a456-426614174000"
]
}
```
```
{
"items": [
{
"artifactsCount": 1,
"downloadCount": 1,
"id": "123e4567-e89b-12d3-a456-426614174000",
"size": "text"
}
]
}
```
### Roll Back a Terraform Backend WorkspaceDirect link to heading(post-v3-versions-id-terraform-backend-rollback)

Promotes a historical Terraform Backend state version as the current state by copying it forward. The promoted state is written with a new serial. The operation is rejected while the workspace is locked.

Rollback successful.

post/v3/versions/\{id\}/terraform-backend/rollback

```
POST /api/v3/versions/{id}/terraform-backend/rollback?account_identifier=text HTTP/1.1
Accept: */*
```
| [Previous Registry V3 Registries](../../artifact-registry/api-reference/registry-v3-registries.md) | [Next Registry V3 Versions](../../artifact-registry/api-reference/registry-v3-versions.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

V3 packages endpoints