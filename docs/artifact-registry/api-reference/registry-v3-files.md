---
title: "registry-v3-files"
path: /artifact-registry/api-reference/registry-v3-files.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Search FilesDirect link to heading(get-v3-files)

get

List files.

Query parameters

account\_identifier string Required

Unique identifier for the Harness account.

org\_identifier string Optional

Unique identifier for the organization within the account.

Example: `default` or `engineering_org`

project\_identifier string Optional

Unique identifier for the project within the organization.

Example: `my_project` or `frontend_services`

registry\_id string Optional

Unique id for the registry.

Example: `12345678-1234-1234-1234-123456789012`

package\_id string Optional

Unique identifier for the package.

version\_id string Optional

Unique identifier for the version.

recipe\_revision\_id string Optional

Internal UUID of the Conan recipe revision \(RREV\) row. Resolves file paths via
node\_entity\_mapping. Requires version\_id.
Mutually exclusive with package\_revision\_id.

package\_revision\_id string Optional

Internal UUID of the Conan package revision \(PREV\) row. Resolves file paths via
node\_entity\_mapping. Requires version\_id.
Mutually exclusive with recipe\_revision\_id.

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

Responses

200

response for list files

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

get/v3/files

```
GET /api/v3/files?account_identifier=text HTTP/1.1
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
   "downloadCmd": "text",
   "downloadUrl": "text",
   "id": "text",
   "md5": "text",
   "name": "text",
   "path": "text",
   "sha1": "text",
   "sha256": "text",
   "sha512": "text",
   "size": "text"
  }
 ],
 "meta": {
  "activeCount": 95,
  "deletedCount": 5
 }
}
```
### Get file detailsDirect link to heading(get-v3-files-id)

Retrieves details for a single file by its id, including its downloadUrl \(GET /files/\{id\}/content\) and Content-Type. Following downloadUrl applies Content-Type and either inline preview or an attachment download.

Path parameters

id string Required

Response containing details for a single file, including its Content-Type.

get/v3/files/\{id\}

```
GET /api/v3/files/{id}?account_identifier=text HTTP/1.1
Accept: */*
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
  "downloadCmd": "text",
  "downloadUrl": "text",
  "id": "text",
  "md5": "text",
  "name": "text",
  "path": "text",
  "sha1": "text",
  "sha256": "text",
  "sha512": "text",
  "size": "text",
  "contentType": "text"
 }
}
```
### Download file using file idDirect link to heading(get-v3-files-id-content)

Download a file using its id.

Response containing file content

application/octet-stream

string · binary Optional

302

Temporary Redirect

get/v3/files/\{id\}/content

```
GET /api/v3/files/{id}/content?account_identifier=text HTTP/1.1
Accept: */*
```
```
binary
```
### Get File MetadataDirect link to heading(get-v3-files-id-metadata)

Retrieves all metadata for a file.

Response containing all metadata entries for the requested entity

get/v3/files/\{id\}/metadata

```
GET /api/v3/files/{id}/metadata?account_identifier=text HTTP/1.1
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
### Upsert File MetadataDirect link to heading(post-v3-files-id-metadata)

post

Creates or overwrites metadata for a file.

Body

Request payload containing metadata key-value pairs to add or update.

post/v3/files/\{id\}/metadata

```
POST /api/v3/files/{id}/metadata?account_identifier=text HTTP/1.1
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
### Replace File MetadataDirect link to heading(put-v3-files-id-metadata)

put

Replaces all metadata for a file.

put/v3/files/\{id\}/metadata

```
PUT /api/v3/files/{id}/metadata?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 90

| [Previous Registry V3 Versions](../../artifact-registry/api-reference/registry-v3-versions.md) | [Next Registry V3 Metadata](../../artifact-registry/api-reference/registry-v3-metadata.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

V3 files endpoints