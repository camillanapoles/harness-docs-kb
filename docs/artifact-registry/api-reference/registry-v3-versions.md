---
title: "registry-v3-versions"
path: /artifact-registry/api-reference/registry-v3-versions.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### List versions of packagesDirect link to heading(get-v3-versions)

get

Lists versions of packages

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

package\_ids string · uuid\[\]Optional

Unique id for the package.

package\_types string\[\]Optional

Registry Package Type

deleted string · enum Optional Default: `exclude`Possible values:

metadata string\[\]Optional

Filter by metadata using key:value format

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

uploaded\_by integer · int64\[\]Optional

Filter by uploaded by user ID.

Example: `uploaded_by=123`

Example: `123`

package\_kind string Optional

refers to package kind which is being used in huggingface packages for model, dataset and terraform packages for module, provider

Example: `model`

tags string\[\]Optional

Filter versions by tag\(s\) \(e.g. Docker/OCI tags pointing at the version\).

Example: `["latest","v1.2.0"]`

registry\_type string · enum Optional

refers to type of registry i.e virtual or upstream

Possible values:

query string Optional

Filter expression in [AIP-160](https://google.aip.dev/160) syntax. Restrictions are joined with `AND`. `OR` combines `=` or `:` restrictions on the same field into an
"any of" match \(`OR` binds tighter than `AND`\), and `NOT` or `-` negates a restriction or a
parenthesized `OR` group. Quote a value that contains spaces or any of `=!<>:()[]{},'"\`, starts
with `-` or `.`, ends with `.`, or is a keyword such as `AND`, `OR` or `NOT`. Inside quotes, `\`
escapes the next character.

Operators: `=`, `!=`, `<`, `<=`, `>`, `>=`, `:` \(has\), `field:*` \(field is set\) and `-field:*`
\(field is unset\). Field names follow the version response keys. `:` is a substring match on
`name`, `packageName` and `registryName` \(`name:2.0` matches `12.0.1`\), a tag match on `tags`, and
the same as `=` elsewhere. With `=` \(or `!=`\), a `*` at the start and/or end of a value matches by
prefix, suffix or substring, case-insensitively: `name = "1.*"`. `:` takes no wildcards other than
the presence test `field:*`, so `name:"1.*"` is rejected with `400`.

A restriction on a field replaces the filter parameter of that field \(`registry_ids`, `package_ids`,
`package_types`, `registry_type`, `package_kind`, `tags`, `deleted`; `createdBy.uid` replaces
`uploaded_by`\), and a `metadata.<key>` restriction replaces the `metadata` item of that key. Bare text
is rejected: use `search_term`.

| Field                    | Values                                              | Operators                    |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------ |
| `packageType`, `registryType`, `packageKind` | enum name                                            | `=` `!=`                     |
| `registryId`, `packageId`          | UUID                                               | `=` `!=`                     |
| `createdBy.uid`, `modifiedBy.uid`      | principal UID                                          | `=` `!=`                     |
| `name`, `packageName`, `registryName`    | string                                              | `=` `!=`, wildcards, `:` \(substring\)      |
| `tags`                    | tag                                               | `=` `!=`, wildcards, `:*`            |
| `isQuarantined`, `prerelease`        | `true`, `false`                                         | `=` `!=`                     |
| `size`                    | bytes                                              | `=` `!=` `<` `<=` `>` `>=`            |
| `createdAt`, `modifiedAt`, `deletedAt`    | RFC 3339, epoch millis or `now-<n>(s,m,h,d,w)`                          | `<` `<=` `>` `>=`; `deletedAt` also `:*`     |
| `semver`                   | semantic version; compared by semver precedence                         | `=` `!=` `<` `<=` `>` `>=`, `:*`         |
| `deleted`                  | `true` \(only deleted\), `false` \(not deleted\); `deleted = true OR deleted = false` lists both | `=` `!=` \(once\)                |
| `artifactKey.<key>`             | string                                              | `=` `!=`, `:*`                  |
| `metadata.<key>`               | string                                              | `=` `!=`, wildcards with `=` only, `:*`; no `OR` |

These restrictions are served from Postgres when the Elasticsearch read path is disabled for the
account: `registryId`, `packageId` and `createdBy.uid` with `=` \(or an `OR` group\), `packageType` and
`registryType` with `=` or `!=`, `packageKind = <kind>`, `tags = <tag>` \(or an `OR` group\),
`deleted` and `metadata.<key> = "<value>"`, each field or key at most once. Any other
restriction is rejected with `400` in that case.

Example: `packageType = MAVEN AND semver >= 2.0.0 AND -tags:* AND createdAt > now-7d`

Responses

200

response for list versions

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

get/v3/versions

```
GET /api/v3/versions?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "hasMore": true,
 "page": 0,
 "size": 20,
 "items": [
  {
   "artifactKey": {
    "ANY_ADDITIONAL_PROPERTY": "anything"
   },
   "createdAt": 1736360000123,
   "createdBy": {
    "display_name": "text",
    "email": "text",
    "type": "text",
    "uid": "text"
   },
   "deletedAt": 1736360000456,
   "deletedBy": {
    "display_name": "text",
    "email": "text",
    "type": "text",
    "uid": "text"
   },
   "id": "123e4567-e89b-12d3-a456-426614174000",
   "isQuarantined": true,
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
   "packageId": "123e4567-e89b-12d3-a456-426614174000",
   "packageKind": "model",
   "packageName": "text",
   "packageType": "DOCKER",
   "projectIdentifier": "text",
   "pullCommand": "text",
   "pushedBy": {
    "display_name": "text",
    "email": "text",
    "type": "text",
    "uid": "text"
   },
   "quarantineReason": "text",
   "registryId": "123e4567-e89b-12d3-a456-426614174000",
   "registryName": "text",
   "registryType": "VIRTUAL"
  }
 ],
 "meta": {
  "activeCount": 95,
  "deletedCount": 5
 }
}
```
### List Conan Recipe RevisionsDirect link to heading(get-v3-versions-id-conan-recipe-revisions)

List finalized Conan recipe revisions for a version.

Path parameters

id string Required

Response to list Conan recipe revisions for a version

get/v3/versions/\{id\}/conan/recipe-revisions

```
GET /api/v3/versions/{id}/conan/recipe-revisions?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "hasMore": true,
 "page": 0,
 "size": 20,
 "items": [
  {
   "downloadCount": 1,
   "id": "123e4567-e89b-12d3-a456-426614174000",
   "lastDownloadedAt": 1,
   "lastPushedAt": 1,
   "packageCount": 1,
   "recipeRevision": "text",
   "size": "text"
  }
 ]
}
```
### Get Conan Recipe Revision DetailDirect link to heading(get-v3-versions-id-conan-recipe-revisions-reciperevisionid-details)

Get a Conan recipe revision \(RREV\) detail.

recipe\_revision\_id string Required

The stable UUID of the recipe revision \(RREV\) row.

Response to get a Conan recipe revision detail

get/v3/versions/\{id\}/conan/recipe-revisions/\{recipe\_revision\_id\}/details

```
GET /api/v3/versions/{id}/conan/recipe-revisions/{recipe_revision_id}/details?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "downloadCount": 1,
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "lastDownloadedAt": 1,
  "lastPushedAt": 1,
  "packageCount": 1,
  "recipeRevision": "text",
  "size": "text"
 }
}
```
### List Conan Packages of a Recipe RevisionDirect link to heading(get-v3-versions-id-conan-recipe-revisions-reciperevisionid-packages)

List the packages \(PKGIDs\) under a Conan recipe revision.

Response to list Conan packages of a recipe revision

get/v3/versions/\{id\}/conan/recipe-revisions/\{recipe\_revision\_id\}/packages

```
GET /api/v3/versions/{id}/conan/recipe-revisions/{recipe_revision_id}/packages?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "hasMore": true,
 "page": 0,
 "size": 20,
 "items": [
  {
   "id": "123e4567-e89b-12d3-a456-426614174000",
   "latestPackageRevision": "text",
   "options": {
    "ANY_ADDITIONAL_PROPERTY": "anything"
   },
   "packageId": "text",
   "settings": {
    "ANY_ADDITIONAL_PROPERTY": "anything"
   },
   "size": "text"
  }
 ]
}
```
### Get Conan Package DetailDirect link to heading(get-v3-versions-id-conan-recipe-revisions-reciperevisionid-packages-packageid-details)

Get a Conan package \(PKGID\) detail with its package revisions.

package\_id string Required

The stable UUID of the package \(PKGID\) row.

Response to get a Conan package detail

get/v3/versions/\{id\}/conan/recipe-revisions/\{recipe\_revision\_id\}/packages/\{package\_id\}/details

```
GET /api/v3/versions/{id}/conan/recipe-revisions/{recipe_revision_id}/packages/{package_id}/details?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "downloadCount": 1,
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "lastDownloadedAt": 1,
  "options": {
   "ANY_ADDITIONAL_PROPERTY": "anything"
  },
  "packageId": "text",
  "packageRevisionCount": 1,
  "recipeRevision": "text",
  "settings": {
   "ANY_ADDITIONAL_PROPERTY": "anything"
  },
  "size": "text"
 }
}
```
### List Conan Package Revisions of a PackageDirect link to heading(get-v3-versions-id-conan-recipe-revisions-reciperevisionid-packages-packageid-package-revisions)

List the package revisions \(PREVs\) under a Conan package.

Response to list Conan package revisions of a package

get/v3/versions/\{id\}/conan/recipe-revisions/\{recipe\_revision\_id\}/packages/\{package\_id\}/package-revisions

```
GET /api/v3/versions/{id}/conan/recipe-revisions/{recipe_revision_id}/packages/{package_id}/package-revisions?account_identifier=text HTTP/1.1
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
   "downloadCount": 1,
   "id": "123e4567-e89b-12d3-a456-426614174000",
   "lastDownloadedAt": 1,
   "packageRevision": "text",
   "size": "text"
  }
 ]
}
```
### Get Conan Package Revision DetailDirect link to heading(get-v3-versions-id-conan-recipe-revisions-reciperevisionid-packages-packageid-package-revisions-p)

Get a Conan package revision \(PREV\) detail.

package\_revision\_id string Required

The stable UUID of the package revision \(PREV\) row.

Response to get a Conan package revision detail

get/v3/versions/\{id\}/conan/recipe-revisions/\{recipe\_revision\_id\}/packages/\{package\_id\}/package-revisions/\{package\_revision\_id\}/details

```
GET /api/v3/versions/{id}/conan/recipe-revisions/{recipe_revision_id}/packages/{package_id}/package-revisions/{package_revision_id}/details?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "createdAt": 1736360000123,
  "downloadCount": 1,
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "lastDownloadedAt": 1,
  "packageRevision": "text",
  "size": "text"
 }
}
```
### List deployments for a versionDirect link to heading(get-v3-versions-id-deployments)

List Harness CD deployments for a specific version. Returns the environments and services that are actively running this version, together with aggregate prod/non-prod counts in `meta`. For OCI-based package types \(DOCKER, HELM\) the artifact is identified by `image:tag` — supply `package_tag` or an empty response is returned. For all other package types the artifact is identified by `package_name/version_name`.

env\_type string · enum Optional

Filter by environment type. Allowed values: `PRODUCTION`, `PRE_PRODUCTION`.

package\_tag string Optional

Tag to use when identifying the artifact in CD. Currently used for Docker images: provide the tag \(e.g. `latest`\) so the artifact is resolved as `image:tag`. For OCI-based package types \(DOCKER, HELM\), if this parameter is omitted no deployment data is returned.

Paginated list of Harness CD deployments for a version

get/v3/versions/\{id\}/deployments

```
GET /api/v3/versions/{id}/deployments?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "hasMore": true,
 "page": 0,
 "size": 20,
 "items": [
  {
   "envIdentifier": "text",
   "envName": "text",
   "envType": "PRODUCTION",
   "infraIdentifier": "text",
   "infraName": "text",
   "instanceCount": 1,
   "lastDeployedAt": 1,
   "lastDeployedBy": {
    "display_name": "text",
    "email": "text",
    "type": "text",
    "uid": "text"
   },
   "orgIdentifier": "text",
   "pipelineExecutionId": "text",
   "pipelineExecutionName": "text",
   "projectIdentifier": "text",
   "serviceIdentifier": "text",
   "serviceName": "text"
  }
 ],
 "meta": {
  "nonProdEnvCount": 1,
  "prodEnvCount": 1
 }
}
```
### Get Version MetadataDirect link to heading(get-v3-versions-id-metadata)

Retrieves all metadata for a version.

Response containing all metadata entries for the requested entity

get/v3/versions/\{id\}/metadata

```
GET /api/v3/versions/{id}/metadata?account_identifier=text HTTP/1.1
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
### Upsert Version MetadataDirect link to heading(post-v3-versions-id-metadata)

post

Creates or overwrites metadata for a version.

Body

Request payload containing metadata key-value pairs to add or update.

post/v3/versions/\{id\}/metadata

```
POST /api/v3/versions/{id}/metadata?account_identifier=text HTTP/1.1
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
### Replace Version MetadataDirect link to heading(put-v3-versions-id-metadata)

put

Replaces all metadata for a version.

put/v3/versions/\{id\}/metadata

```
PUT /api/v3/versions/{id}/metadata?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 90

### Add tags to version of packageDirect link to heading(post-v3-versions-id-tags)

Add tags to version of package. Currently supported for only OCI package.

tags string\[\]Required

204

Tags added successfully

```
No content
```
post/v3/versions/\{id\}/tags

```
POST /api/v3/versions/{id}/tags?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 17

{
"tags": [
"text"
]
}
```
### Rebuild metadata for all versions in a registryDirect link to heading(post-v3-versions-rebuild-metadata)

Trigger metadata rebuild for all versions in a registry

Request to rebuild metadata for all versions in a registry

registryId string Required

UUID of the registry to rebuild metadata for

202

Rebuild metadata request accepted for processing

post/v3/versions/rebuild-metadata

```
POST /api/v3/versions/rebuild-metadata?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 21

{
"registryId": "text"
}
```
### Get statistics for multiple versionsDirect link to heading(post-v3-versions-stats)

Get statistics \(deploymentMetadata, downloadCount, fileCount, scanStatus, scanID, size, artifactKey\) for a list of versions by their UUIDs.

Request input for fetching version statistics

versionIds string · uuid\[\] · max: 100 Required

List of version UUIDs to fetch statistics for

Response containing statistics for the requested versions

Response body containing version statistics

post/v3/versions/stats

```
POST /api/v3/versions/stats?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 55

{
"versionIds": [
"123e4567-e89b-12d3-a456-426614174000"
]
}
```
```
{
"items": [
{
"deploymentMetadata": {
"nonProdEnvCount": 1,
"prodEnvCount": 1
},
"digestCount": 1,
"downloadCount": 1,
"fileCount": 1,
"firewallMode": "ENABLED",
"id": "123e4567-e89b-12d3-a456-426614174000",
"lastScannedAt": "text",
"scanID": "123e4567-e89b-12d3-a456-426614174000",
"scanStatus": "ALLOWED",
"size": "text",
"vulnerabilityMetadata": {
"abandoned": true,
"criticalVulnerabilities": 1,
"highVulnerabilities": 1,
"infoVulnerabilities": 1,
"isMalicious": true,
"lowVulnerabilities": 1,
"mediumVulnerabilities": 1,
"ossRiskLevel": "text",
"purl": "text",
"totalVulnerabilities": 1
}
}
]
}
```
| [Previous Registry V3 Packages](../../artifact-registry/api-reference/registry-v3-packages.md) | [Next Registry V3 Files](../../artifact-registry/api-reference/registry-v3-files.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

V3 versions endpoints