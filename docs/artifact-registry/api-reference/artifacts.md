---
title: "artifacts"
path: /artifact-registry/api-reference/artifacts.md
depth: 2
in_degree: 1
out_degree: 2
images_b64: 0
---
### Redirect to Harness Artifact PageDirect link to heading(get-v1-registry-registryidentifier-artifact-artifact-redirect)

get

Redirect to Harness Artifact Page

Path parameters

registry\_identifier string Required

Unique registry Identifier in a account.

artifact string Required

Name of the artifact.

The value depends on whether the name contains a slash \(`/`\):
- If the artifact name **contains `/`**, append a trailing `/+` at the end.
- Example: `mygroup/myartifact/+`
- If the artifact name **does not contain `/`**, use the plain name.
- Example: `myartifact`

This is used internally to distinguish between namespaced and flat artifact names.

Example: `{"summary":"Flat artifact name","value":"myartifact"}`

Query parameters

accountIdentifier string Optional

Account Identifier

version string Optional

Version

Responses

302

Temporary Redirect

400

The request was invalid or malformed

application/json

401

Authentication failed or missing credentials

403

Access denied due to insufficient permissions

404

The requested resource was not found

500

An unexpected server error occurred

get/v1/registry/\{registry\_identifier\}/artifact/\{artifact\}/redirect

```
GET /api/v1/registry/{registry_identifier}/artifact/{artifact}/redirect HTTP/1.1
Accept: */*
```
```
No content
```
### Delete ArtifactDirect link to heading(delete-v1-registry-registryref-artifact-artifact)

delete

Delete Artifact.

registry\_ref string Required

Reference to the scope in which the registry exists.

Format depends on the scope:
- **Account-level**: `account_id/registry_name/+`
- **Organization-level**: `account_id/org_id/registry_name/+`
- **Project-level**: `account_id/org_id/project_id/registry_name/+`

The `/+` suffix is used internally to route scoped requests.
It must be included **exactly as shown** in the URL.

Example: `{"description":"Only account ID, scoped at account level","summary":"Account-level registry","value":"acc123/registry123/+"}`

artifact\_type string · enum Optional

artifact type.

Possible values:

200

Generic success response

status string · enum Required

Request processing status indicator

delete/v1/registry/\{registry\_ref\}/artifact/\{artifact\}

```
DELETE /api/v1/registry/{registry_ref}/artifact/{artifact} HTTP/1.1
Accept: */*
```
```
{
 "status": "SUCCESS"
}
```
### Update Artifact LabelsDirect link to heading(put-v1-registry-registryref-artifact-artifact-labels)

put

Update Artifact Labels.

Body

labels string\[\]Required

response to get artifact label response

put/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/labels

```
PUT /api/v1/registry/{registry_ref}/artifact/{artifact}/labels HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 19

{
 "labels": [
  "text"
 ]
}
```
```
{
 "data": {
  "artifactType": "model",
  "createdAt": "text",
  "deletedAt": "text",
  "downloadsCount": 1,
  "imageName": "text",
  "labels": [
   "text"
  ],
  "modifiedAt": "text",
  "packageType": "DOCKER",
  "registryUUID": "text",
  "uuid": "text"
 },
 "status": "SUCCESS"
}
```
### Get Artifact StatsDirect link to heading(get-v1-registry-registryref-artifact-artifact-stats)

Get Artifact Stats.

from string Optional

Date. Format - MM/DD/YYYY

to string Optional

response to get artifact stats response

get/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/stats

```
GET /api/v1/registry/{registry_ref}/artifact/{artifact}/stats HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "downloadCount": 1,
  "downloadSize": 1,
  "totalStorageSize": 1,
  "uploadSize": 1
 },
 "status": "SUCCESS"
}
```
### Get Artifact SummaryDirect link to heading(get-v1-registry-registryref-artifact-artifact-summary)

Get Artifact Summary.

response to get artifact summary

get/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/summary

```
GET /api/v1/registry/{registry_ref}/artifact/{artifact}/summary HTTP/1.1
Accept: */*
```
### List OCI Artifact tagsDirect link to heading(get-v1-registry-registryref-artifact-artifact-tags)

Lists OCI Artifact Tags.

page integer · int64 Optional

Current page number

Default: `1`

size integer · int64 Optional

Number of items per page

Default: `20`

search\_term string Optional

search Term.

response for list tags info of an OCI artifact

get/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/tags

```
GET /api/v1/registry/{registry_ref}/artifact/{artifact}/tags HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "itemCount": 1,
  "ociArtifactTags": [
   {
    "digest": "text",
    "name": "text"
   }
  ],
  "pageCount": 100,
  "pageIndex": 0,
  "pageSize": 1
 },
 "status": "SUCCESS"
}
```
### Delete an Artifact VersionDirect link to heading(delete-v1-registry-registryref-artifact-artifact-version-version)

Delete Artifact Version.

version string Required

Name of Artifact Version.

filters string\[\]Optional

Key-value filters for artifact version. Repeat the parameter once per filter.
Format per entry: key:value
Example: ?filters=architecture:amd64&filters=distribution:ubuntu

Example: `architecture:amd64`

delete/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/version/\{version\}

```
DELETE /api/v1/registry/{registry_ref}/artifact/{artifact}/version/{version} HTTP/1.1
Accept: */*
```
### Create a bulk download requestDirect link to heading(get-v1-registry-registryref-artifact-artifact-version-version-bulk-download)

Create a bulk download request

Response containing status of bulk download operation

get/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/version/\{version\}/bulk-download

```
GET /api/v1/registry/{registry_ref}/artifact/{artifact}/version/{version}/bulk-download HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "downloadId": "12345678-1234-1234-1234-123456789012"
 },
 "status": "SUCCESS"
}
```
### Describe Artifact DeploymentsDirect link to heading(get-v1-registry-registryref-artifact-artifact-version-version-deploymentdetails)

Get Artifact Deployments

env\_type string · enum Optional

Environment Type

sort\_order string Optional

sortOrder

sort\_field string Optional

sortField

version\_type string · enum Optional

Version Type.

response to get docker artifact deployments details

get/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/version/\{version\}/deploymentdetails

```
GET /api/v1/registry/{registry_ref}/artifact/{artifact}/version/{version}/deploymentdetails HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "deployments": {
   "deployments": [
    {
     "count": 1,
     "envIdentifier": "text",
     "envName": "text",
     "envType": "PreProduction",
     "infraIdentifier": "text",
     "infraName": "text",
     "lastDeployedAt": "text",
     "lastDeployedById": "text",
     "lastDeployedByName": "text",
     "lastPipelineExecutionId": "text",
     "lastPipelineExecutionName": "text",
     "orgIdentifier": "text",
     "pipelineId": "text",
     "projectIdentifier": "text",
     "serviceIdentifier": "text",
     "serviceName": "text"
    }
   ],
   "itemCount": 1,
   "pageCount": 100,
   "pageIndex": 0,
   "pageSize": 1
  },
  "deploymentsStats": {
   "PreProduction": 1,
   "Production": 1
  }
 },
 "status": "SUCCESS"
}
```
### Describe Artifact DetailsDirect link to heading(get-v1-registry-registryref-artifact-artifact-version-version-details)

Get Artifact Details

childVersion string Optional

Child version incase of Docker artifacts.

response to get artifact details

get/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/version/\{version\}/details

```
GET /api/v1/registry/{registry_ref}/artifact/{artifact}/version/{version}/details HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "artifactKey": {
   "ANY_ADDITIONAL_PROPERTY": "text"
  },
  "artifactType": "model",
  "createdAt": "text",
  "createdBy": {
   "display_name": "text",
   "email": "text",
   "type": "text",
   "uid": "text"
  },
  "deletedAt": "text",
  "downloadCount": 1,
  "isQuarantined": true,
  "modifiedAt": "text",
  "name": "text",
  "packageType": "DOCKER",
  "quarantineReason": "text",
  "size": "text",
  "version": "text",
  "pullCommand": "text"
 },
 "status": "SUCCESS"
}
```
### Get Artifact fileDirect link to heading(get-v1-registry-registryref-artifact-artifact-version-version-file-filename)

just validate existence of Artifact file

file\_name string Required

Name of Artifact File.

response to head artifact file

downloadUrl string Required

download url of artifact

get/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/version/\{version\}/file/\{file\_name\}

```
GET /api/v1/registry/{registry_ref}/artifact/{artifact}/version/{version}/file/{file_name} HTTP/1.1
Accept: */*
```
```
{
 "downloadUrl": "text",
 "status": "SUCCESS"
}
```
### Describe Artifact filesDirect link to heading(get-v1-registry-registryref-artifact-artifact-version-version-files)

Get Artifact files

response to get artifact files

get/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/version/\{version\}/files

```
GET /api/v1/registry/{registry_ref}/artifact/{artifact}/version/{version}/files HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "files": [
   {
    "checksums": [
     "text"
    ],
    "createdAt": "text",
    "downloadCommand": "text",
    "name": "text",
    "path": "text",
    "size": "text"
   }
  ],
  "itemCount": 1,
  "pageCount": 100,
  "pageIndex": 0,
  "pageSize": 1
 },
 "status": "SUCCESS"
}
```
### Get Artifact Version SummaryDirect link to heading(get-v1-registry-registryref-artifact-artifact-version-version-summary)

Get Artifact Version Summary.

digest string Optional

Digest.

response to get docker artifact version summary

get/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/version/\{version\}/summary

```
GET /api/v1/registry/{registry_ref}/artifact/{artifact}/version/{version}/summary HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "artifactKey": {
   "ANY_ADDITIONAL_PROPERTY": "text"
  },
  "artifactType": "model",
  "deletedAt": "text",
  "firewallMode": "ENABLED",
  "imageName": "text",
  "imageUUID": "text",
  "isQuarantined": true,
  "lastScannedAt": "text",
  "packageType": "DOCKER",
  "purl": "text",
  "quarantineReason": "text",
  "registryType": "VIRTUAL",
  "registryUUID": "text",
  "scanId": "text",
  "scanStatus": "WARN",
  "sscaArtifactId": "text",
  "sscaArtifactSourceId": "text",
  "stoExecutionId": "text",
  "stoPipelineId": "text",
  "uuid": "text",
  "version": "text"
 },
 "status": "SUCCESS"
}
```
### List Artifact VersionsDirect link to heading(get-v1-registry-registryref-artifact-artifact-versions)

Lists all the Artifact Versions.

deleted string · enum Optional

Filter for soft-deleted entities

Default: `exclude`Possible values:

response for list versions of artifact

get/v1/registry/\{registry\_ref\}/artifact/\{artifact\}/versions

```
GET /api/v1/registry/{registry_ref}/artifact/{artifact}/versions HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "artifactVersions": [
   {
    "artifactKey": {
     "ANY_ADDITIONAL_PROPERTY": "text"
    },
    "artifactType": "model",
    "deletedAt": "text",
    "deploymentMetadata": {
     "nonProdEnvCount": 1,
     "prodEnvCount": 1
    },
    "digestCount": 1,
    "downloadsCount": 1,
    "fileCount": 1,
    "firewallMode": "ENABLED",
    "isQuarantined": true,
    "lastModified": "text",
    "lastScannedAt": "text",
    "metadata": {
     "ANY_ADDITIONAL_PROPERTY": "anything"
    },
    "name": "text",
    "opaMetadataValidation": true,
    "packageType": "DOCKER",
    "pullCommand": "text",
    "quarantineReason": "text",
    "registryIdentifier": "text",
    "registryPath": "text",
    "registryType": "VIRTUAL",
    "registryUUID": "text",
    "scanId": "text",
    "scanStatus": "WARN",
    "size": "text",
    "uuid": "text"
   }
  ],
  "itemCount": 1,
  "pageCount": 100,
  "pageIndex": 0,
  "pageSize": 1
 },
 "status": "SUCCESS"
}
```
### List Artifact LabelsDirect link to heading(get-v1-registry-registryref-artifact-labels)

List Artifact Labels.

response for list artifact labels

get/v1/registry/\{registry\_ref\}/artifact/labels

```
GET /api/v1/registry/{registry_ref}/artifact/labels HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "itemCount": 1,
  "labels": [
   "text"
  ],
  "pageCount": 100,
  "pageIndex": 0,
  "pageSize": 1
 },
 "status": "SUCCESS"
}
```
### Get Artifact StatsDirect link to heading(get-v1-registry-registryref-artifact-stats)

get/v1/registry/\{registry\_ref\}/artifact/stats

```
GET /api/v1/registry/{registry_ref}/artifact/stats HTTP/1.1
Accept: */*
```
| [Previous Registries](../../artifact-registry/api-reference.md) | [Next Docker Artifacts](../../artifact-registry/api-reference/docker-artifacts.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

APIs to get, list artifacts