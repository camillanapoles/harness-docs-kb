---
title: "helm-artifacts"
path: /artifact-registry/api-reference/helm-artifacts.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Describe Helm Artifact DetailDirect link to heading(get-v1-registry-registryref-artifact-artifact-version-version-helm-details)

get

Get Helm Artifact Details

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

artifact string Required

Name of the artifact.

The value depends on whether the name contains a slash \(`/`\):
- If the artifact name **contains `/`**, append a trailing `/+` at the end.
- Example: `mygroup/myartifact/+`
- If the artifact name **does not contain `/`**, use the plain name.
- Example: `myartifact`

This is used internally to distinguish between namespaced and flat artifact names.

Example: `{"summary":"Flat artifact name","value":"myartifact"}`

version string Required

Name of Artifact Version.

Query parameters

version\_type string · enum Optional

Version Type.

Possible values:

Responses

200

response to get helm artifact detail

application/json

status string · enum Required

Request processing status indicator

400

The request was invalid or malformed

401

Authentication failed or missing credentials

403

Access denied due to insufficient permissions

404

The requested resource was not found

500

An unexpected server error occurred

get/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/version/\{version\}/helm/details

```
GET /api/v1/registry/{registry_ref}/artifact/{artifact}/version/{version}/helm/details HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "artifact": "text",
  "createdAt": "text",
  "downloadsCount": 1,
  "metadata": {
   "ANY_ADDITIONAL_PROPERTY": "anything"
  },
  "modifiedAt": "text",
  "packageType": "DOCKER",
  "pullCommand": "text",
  "pullCommandByDigest": "text",
  "registryPath": "text",
  "size": "text",
  "url": "text",
  "version": "text"
 },
 "status": "SUCCESS"
}
```
### Describe Helm Artifact ManifestDirect link to heading(get-v1-registry-registryref-artifact-artifact-version-version-helm-manifest)

Get Helm Artifact Manifest

response to get helm artifact manifest

get/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/version/\{version\}/helm/manifest

```
GET /api/v1/registry/{registry_ref}/artifact/{artifact}/version/{version}/helm/manifest HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "manifest": "text"
 },
 "status": "SUCCESS"
}
```
| [Previous Docker Artifacts](../../artifact-registry/api-reference/docker-artifacts.md) | [Next Webhooks](../../artifact-registry/api-reference/webhooks.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

APIs to get details of helm artifacts