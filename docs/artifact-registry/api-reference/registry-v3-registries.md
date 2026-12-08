---
title: "registry-v3-registries"
path: /artifact-registry/api-reference/registry-v3-registries.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### List registriesDirect link to heading(get-v3-registries)

get

Lists registries.

Query parameters

account\_identifier string Required

Unique identifier for the Harness account.

org\_identifier string Optional

Unique identifier for the organization within the account.

Example: `default` or `engineering_org`

project\_identifier string Optional

Unique identifier for the project within the organization.

Example: `my_project` or `frontend_services`

package\_types string\[\]Optional

Registry Package Type

type string · enum Optional

Registry Type

Possible values:

metadata string\[\]Optional

Filter by metadata using key:value format

scope string · enum Optional

**Scope of registries to list**
- **none** – current space only \(default\)  \* **ancestors** – current space **plus** all parent spaces  \* **descendants** – current space **plus** all child spaces
If omitted, `none` is assumed.

deleted string · enum Optional Default: `exclude`Possible values:

signing\_key\_id string Optional

Filter registries by signing key ID \(UUID\)

is\_internal boolean Optional

Filter registries by whether they are internal \(system-managed\).

When `true`, only internal registries in the requested scope are returned.
When `false`, only non-internal registries are returned. If omitted, both
internal and non-internal registries are returned.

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

A restriction on a field replaces the filter parameter of that field \(`type`, `package_types`, `deleted`,
`signing_key_id`, `is_internal`\), and a `metadata.<key>` restriction replaces the `metadata` item of that
key. Bare text is rejected: use `search_term`.

| Field      | Values                                              | Operators                               |
| ---------------- | ------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------- |
| `type`      | `VIRTUAL`, `UPSTREAM`                                      | `=` `!=`                               |
| `packageType`  | enum name                                            | `=` `!=`                               |
| `deleted`    | `true` \(only deleted\), `false` \(not deleted\); `deleted = true OR deleted = false` lists both | `=` `!=` \(once\)                           |
| `signingKeyId`  | UUID                                               | `=` `!=`                               |
| `isInternal`   | `true`, `false`                                         | `=` `!=`                               |
| `metadata.<key>` | string                                              | `=` `!=`, `:` \(same as `=`\), wildcards with `=` only, `:*`; no `OR` |

`metadata.<key> != "<value>"` also matches registries without the key. With `=` \(or `!=`\), a `*` at the
start and/or end of a metadata value matches by prefix, suffix or substring: `metadata.team = "co*"`.

These restrictions are served from Postgres when the Elasticsearch read path is disabled for the
account: `type`, `packageType` and `isInternal` with `=` or `!=`, `signingKeyId = <id>`,
`deleted` and `metadata.<key> = "<value>"`, each field or key at most once. Any other
restriction is rejected with `400` in that case.

Example: `metadata.team = "core" AND (packageType = MAVEN OR packageType = NPM) AND type != UPSTREAM`

Responses

200

response for list registry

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

get/v3/registries

```
GET /api/v3/registries?account_identifier=text HTTP/1.1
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
   "description": "text",
   "id": "123e4567-e89b-12d3-a456-426614174000",
   "isInternal": true,
   "isPublic": true,
   "modifiedAt": 1736360000123,
   "modifiedBy": {
    "display_name": "text",
    "email": "text",
    "type": "text",
    "uid": "text"
   },
   "name": "text",
   "opaMetadataValidation": true,
   "orgIdentifier": "text",
   "packageType": "DOCKER",
   "path": "text",
   "projectIdentifier": "text",
   "type": "VIRTUAL",
   "url": "text"
  }
 ],
 "meta": {
  "activeCount": 95,
  "deletedCount": 5
 }
}
```
### Create a RegistryDirect link to heading(post-v3-registries)

post

Creates a registry in the scope given by the account, org and project identifiers. The scope is taken from the query parameters, so the body carries no parent reference.

Body

Body for creating a registry. The parent scope comes from the
account\_identifier, org\_identifier and project\_identifier query
parameters, so there is no parent reference here.

`cleanupPolicy` is not accepted. Cleanup policies are deprecated, so a new registry is
never created with one; the field is left out rather than accepted and discarded
silently. Policies on registries that already have them are reported by the single
registry responses and are not removed by this API.

allowedPattern string\[\]Optional

Patterns of artifacts allowed in this registry.

blockedPattern string\[\]Optional

Patterns of artifacts blocked from this registry.

description string Optional

Human readable description of the registry.

identifier string Required

Identifier of the registry, unique within the parent scope. This is the only identifier accepted on create, because no UUID exists yet.

isPublic boolean Optional

Whether the registry is readable without authentication.

opaMetadataValidation boolean Optional

Whether OPA metadata validation is enforced on this registry.

packageType string Required

Package type. Known values include: DOCKER, MAVEN, PYTHON, GENERIC, HELM, HELM\_HTTP, NUGET, NPM, RPM, CARGO, COMPOSER, GO, HUGGINGFACE, CONDA, DART, SWIFT, PUPPET, RUBY, RAW, DEBIAN, CONAN, TERRAFORM, TERRAFORM\_BACKEND, CRAN, WOLFI, ALPINE, APM. This field is extensible; clients must handle unknown values.

Example: `DOCKER`

policyRefs string\[\]Optional

References to Harness OPA policy sets to apply to this registry. These are Harness platform entities addressed by identifier and scope across all of Harness, so they are not UUIDs.

201

response for a single registry

Registry Metadata

deletedAt integer · int64 · nullable Optional

Unix timestamp in milliseconds when the resource was soft-deleted

Example: `1736360000456`

id string · uuid Required

Indicates that the registry is internal \(system-managed\).

isPublic boolean Required

modifiedAt integer · int64 · nullable Optional

Unix timestamp in milliseconds when the resource was last modified

Example: `1736360000123`

name string Required

path string Optional

type string · enum Required

refers to type of registry i.e virtual or upstream

url string Required

createdAt integer · int64 · nullable Optional

Unix timestamp in milliseconds when the resource was created

References to Harness OPA policy sets applied to this registry. These are Harness platform entities addressed by identifier and scope across all of Harness, so they are not UUIDs.

post/v3/registries

```
POST /api/v3/registries?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 491

{
 "allowedPattern": [
  "text"
 ],
 "blockedPattern": [
  "text"
 ],
 "config": {
  "type": "VIRTUAL",
  "debianConfig": {
   "optionalIndexCompressionFormats": [
    ".xz"
   ],
   "remoteIndexedArchitectures": [
    "text"
   ]
  },
  "signingConfig": {
   "keyId": "123e4567-e89b-12d3-a456-426614174000",
   "signingEnabled": false
  },
  "upstreamProxies": [
   "123e4567-e89b-12d3-a456-426614174000"
  ]
 },
 "description": "text",
 "identifier": "text",
 "isPublic": true,
 "opaMetadataValidation": true,
 "packageType": "DOCKER",
 "policyRefs": [
  "text"
 ],
 "scanners": [
  {
   "name": "AQUA_TRIVY"
  }
 ]
}
```
```
{
 "deletedAt": 1736360000456,
 "deletedBy": {
  "display_name": "text",
  "email": "text",
  "type": "text",
  "uid": "text"
 },
 "description": "text",
 "id": "123e4567-e89b-12d3-a456-426614174000",
 "isInternal": true,
 "isPublic": true,
 "modifiedAt": 1736360000123,
 "modifiedBy": {
  "display_name": "text",
  "email": "text",
  "type": "text",
  "uid": "text"
 },
 "name": "text",
 "opaMetadataValidation": true,
 "orgIdentifier": "text",
 "packageType": "DOCKER",
 "path": "text",
 "projectIdentifier": "text",
 "type": "VIRTUAL",
 "url": "text",
 "allowedPattern": [
  "text"
 ],
 "blockedPattern": [
  "text"
 ],
 "cleanupPolicy": [
  {
   "expireDays": 1,
   "name": "text",
   "packagePrefix": [
    "text"
   ],
   "versionPrefix": [
    "text"
   ]
  }
 ],
 "config": {
  "type": "VIRTUAL",
  "debianConfig": {
   "optionalIndexCompressionFormats": [
    ".xz"
   ],
   "remoteIndexedArchitectures": [
    "text"
   ]
  },
  "signingConfig": {
   "keyId": "123e4567-e89b-12d3-a456-426614174000",
   "signingEnabled": false
  },
  "upstreamProxies": [
   "123e4567-e89b-12d3-a456-426614174000"
  ]
 },
 "createdAt": 1736360000123,
 "policyRefs": [
  "text"
 ],
 "scanners": [
  {
   "name": "AQUA_TRIVY"
  }
 ]
}
```
### Get a RegistryDirect link to heading(get-v3-registries-id)

Retrieves a single registry by its UUID, including its configuration and other nested settings that are omitted from list results. Soft-deleted registries are returned as well, so that a caller holding a UUID can read one in order to restore it; `deletedAt` and `deletedBy` report the deletion.

Path parameters

id string Required

get/v3/registries/\{id\}

```
GET /api/v3/registries/{id}?account_identifier=text HTTP/1.1
Accept: */*
```
### Replace a registryDirect link to heading(put-v3-registries-id)

put

Replaces a registry's mutable fields with the request body. The body is the complete desired state, so any field omitted from it is cleared — a caller that sends only the field it wants to change will wipe the rest. Use `PATCH` for that; it changes only the keys it receives.

The mutable fields of a registry. `PATCH` and `PUT` share this body and differ only in how
they read an absent field: `PATCH` leaves it exactly as it is, `PUT` clears it. So the same
object means "change only these keys" to one verb and "this is the registry's complete
desired state" to the other.

Per-field notes below are written for both verbs: "clears it" is what `PUT` does with an
omitted field and what either verb does with an explicitly empty one \(`""` for description,
`[]` for the list fields\).

The registry's identifier, package type and scope are not here. The path id already
resolves all three, and changing any of them is rejected by the registry model rather than
being an update of this registry.

`config` is never merged key by key. Supplying it replaces the whole type-specific
configuration, so it has to be sent complete — including `type`, which must match the
registry's existing type, because VIRTUAL and UPSTREAM keep their settings in different
tables and switching is a different registry rather than an edit of this one. When an
upstream registry's credentials or URL change, the referenced secret is re-authorized
against the caller. `PUT` requires it: replacing a registry without its configuration is
not a meaningful state. `PATCH` does not, and omitting it keeps the current one verbatim.

`cleanupPolicy`, `scanners`, `policyRefs` and `isInternal` are not accepted by either verb.
Cleanup policies are deprecated; scanners and policy references are written by a v1-only
code path that neither endpoint reaches; and `isInternal` is not settable on any API
version — v1 accepts the key and ignores it, deriving the flag from the registry it already
has. Accepting any of them here would take the value and discard it silently, so they are
rejected instead. Use the v1 registry update if you need to change scanners or policy
references.

Scanner and policy rows are left untouched by either verb. Cleanup policy rows are the one
exception to "omitted fields are unchanged", and for `PATCH` which body you send decides it:
a patch of `description`, `allowedPattern` or `blockedPattern` alone updates those columns in
place and leaves the policy rows alone, while a patch touching `config`, `isPublic` or
`opaMetadataValidation` is applied by the v1 full-replacement update, which reconciles the
policy table from a body that carries no policies and so deletes every row. `PUT` always
takes that path, so it always clears them. A registry that still has cleanup policies
therefore loses them on its next `PUT` or settings patch. This is what the v1 update already
does with a body that omits the key, so it is not new behaviour, but within `PATCH` it is
asymmetric — read `cleanupPolicy` back from the single-registry response if you need to know
whether a registry has rows to lose.

allowedPattern string\[\] · max: 100 Optional

Replaces the allowed-pattern list. Send `[]` to clear it.

blockedPattern string\[\] · max: 100 Optional

Replaces the blocked-pattern list. Send `[]` to clear it.

description string · max: 5000 Optional

Replaces the description. Send `""` to clear it.

Sets anonymous read access. Rejected when public access is disabled for the account, or when the registry proxies a private upstream.

Sets whether OPA metadata validation is enforced on this registry.

put/v3/registries/\{id\}

```
PUT /api/v3/registries/{id}?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 391

{
 "allowedPattern": [
  "text"
 ],
 "blockedPattern": [
  "text"
 ],
 "config": {
  "type": "VIRTUAL",
  "debianConfig": {
   "optionalIndexCompressionFormats": [
    ".xz"
   ],
   "remoteIndexedArchitectures": [
    "text"
   ]
  },
  "signingConfig": {
   "keyId": "123e4567-e89b-12d3-a456-426614174000",
   "signingEnabled": false
  },
  "upstreamProxies": [
   "123e4567-e89b-12d3-a456-426614174000"
  ]
 },
 "description": "text",
 "isPublic": true,
 "opaMetadataValidation": true
}
```
### Partially update a registryDirect link to heading(patch-v3-registries-id)

patch

Partially updates a registry. Only the fields present in the request body are modified; omitted fields keep their current values. Use this instead of the v1 `PUT /registry/{registry_ref}`, which replaces the whole registry and therefore clears any field left out of the body.

patch/v3/registries/\{id\}

```
PATCH /api/v3/registries/{id}?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 391

### Get Registry MetadataDirect link to heading(get-v3-registries-id-metadata)

Retrieves all metadata for a registry.

Response containing all metadata entries for the requested entity

get/v3/registries/\{id\}/metadata

```
GET /api/v3/registries/{id}/metadata?account_identifier=text HTTP/1.1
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
### Upsert Registry MetadataDirect link to heading(post-v3-registries-id-metadata)

Creates or overwrites metadata for a registry.

Request payload containing metadata key-value pairs to add or update.

post/v3/registries/\{id\}/metadata

```
POST /api/v3/registries/{id}/metadata?account_identifier=text HTTP/1.1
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
### Replace Registry MetadataDirect link to heading(put-v3-registries-id-metadata)

Replaces all metadata for a registry.

put/v3/registries/\{id\}/metadata

```go
PUT /api/v3/registries/{id}/metadata?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 90

### Get registry public keyDirect link to heading(get-v3-registries-id-public-key)

Returns the public key for the signing key attached to a registry. This is a public endpoint \(no auth required\) used by package managers \(apt, apk\) to fetch the repository signing key.

Public key content

text/plain

string Optional Example: `-----BEGIN PGP PUBLIC KEY BLOCK----- ... -----END PGP PUBLIC KEY BLOCK-----`

get/v3/registries/\{id\}/public-key

```
GET /api/v3/registries/{id}/public-key?account_identifier=text HTTP/1.1
Accept: */*
```
```
-----BEGIN PGP PUBLIC KEY BLOCK-----
...
-----END PGP PUBLIC KEY BLOCK-----
```
### Rebuild the index for a registryDirect link to heading(post-v3-registries-id-rebuild-index)

Trigger an asynchronous rebuild of the repository index for the given registry. The rebuild runs in the background; this endpoint returns immediately once the request is accepted. Index rebuild is package-type specific. Registries whose package type does not maintain a rebuildable index return 405.

202

Registry index rebuild request accepted for processing

405

Index rebuild is not supported for this registry's package type.

post/v3/registries/\{id\}/rebuild-index

```
POST /api/v3/registries/{id}/rebuild-index?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "status": "PENDING",
  "statusUrl": "text"
 }
}
```
### Get the status of a registry index rebuildDirect link to heading(get-v3-registries-id-rebuild-index-requestid)

Get the status of a registry index rebuild requested through RebuildRegistryIndexV3. The status tracks this request only. A request made while a rebuild is already running stays PENDING until the follow-up rebuild that includes it starts.

request\_id string Required

The request id \(UUID\) returned when the index rebuild was requested. A malformed UUID returns 400.

Status of a registry index rebuild request

get/v3/registries/\{id\}/rebuild-index/\{request\_id\}

```
GET /api/v3/registries/{id}/rebuild-index/{request_id}?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "message": "text",
  "status": "PENDING",
  "updatedAt": 1
 }
}
```
### Get statistics for multiple registriesDirect link to heading(post-v3-registries-stats)

Get statistics \(packageCount, size, downloadCount, artifactsCount\) for a list of registries by their UUIDs.

Request input for fetching registry statistics

registryIds string · uuid\[\] · max: 100 Required

List of registry UUIDs to fetch statistics for

Response containing statistics for the requested registries

Response body containing registry statistics

post/v3/registries/stats

```
POST /api/v3/registries/stats?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 56

{
 "registryIds": [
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
   "packageCount": 1,
   "size": "text"
  }
 ]
}
```
| [Previous Webhooks](../../artifact-registry/api-reference/webhooks.md) | [Next Registry V3 Packages](../../artifact-registry/api-reference/registry-v3-packages.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

V3 registries endpoints