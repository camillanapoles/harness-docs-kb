---
title: "quarantine"
path: /artifact-registry/api-reference/quarantine.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### quarantineFilePathDirect link to heading(put-v1-registry-registryref-quarantine)

put

quarantine file path

Path parameters

registry\_ref string Required

Reference to the scope in which the registry exists.

Format depends on the scope:
- **Account-level**: `account_id/registry_name/+`
- **Organization-level**: `account_id/org_id/registry_name/+`
- **Project-level**: `account_id/org_id/project_id/registry_name/+`

The `/+` suffix is used internally to route scoped requests.
It must be included **exactly as shown** in the URL.

Example: `{"description":"Only account ID, scoped at account level","summary":"Account-level registry","value":"acc123/registry123/+"}`

Body

artifact string Required

artifactType string Optional

reason string Required

version string Optional

Responses

200

quarantine path response

application/json

status string · enum Required

Request processing status indicator

Possible values:

400

The request was invalid or malformed

401

Authentication failed or missing credentials

403

Access denied due to insufficient permissions

500

An unexpected server error occurred

put/v1/registry/\{registry\_ref\}/quarantine

```
PUT /api/v1/registry/{registry_ref}/quarantine HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 148

{
 "artifact": "text",
 "artifactKeyFilters": {
  "ANY_ADDITIONAL_PROPERTY": "text"
 },
 "artifactType": "text",
 "filePath": "text",
 "reason": "text",
 "version": "text"
}
```
```
{
 "data": {
  "artifactId": 1,
  "filePath": "text",
  "id": "text",
  "reason": "text",
  "registryId": 1,
  "versionId": 1
 },
 "status": "SUCCESS"
}
```
### deleteQuarantineFilePathDirect link to heading(delete-v1-registry-registryref-quarantine)

delete

delete Quarantine file path

Query parameters

artifact string Optional

Artifat

Version

file\_path string Optional

filePath

artifact\_type string · enum Optional

artifact type.

filters string\[\]Optional

Key-value filters for artifact version. Repeat the parameter once per filter.
Format per entry: key:value
Example: ?filters=architecture:amd64&filters=distribution:ubuntu

Example: `architecture:amd64`

Generic success response

delete/v1/registry/\{registry\_ref\}/quarantine

```
DELETE /api/v1/registry/{registry_ref}/quarantine HTTP/1.1
Accept: */*
```
```
{
 "status": "SUCCESS"
}
```
| [Previous Registry V3 Signing Keys](../../artifact-registry/api-reference/registry-v3-signing-keys.md) | [Next Replication](../../artifact-registry/api-reference/replication.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.