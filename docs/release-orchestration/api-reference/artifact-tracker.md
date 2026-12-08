---
title: "artifact-tracker"
path: /release-orchestration/api-reference/artifact-tracker.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### List service mappingsDirect link to heading(get-v1-artifact-tracker-service-mappings)

get

Query parameters

orgIdentifier string Optional

Organisation Identifier

projectIdentifier string Optional

Project Identifier

page integer Optional Default: `0`

size integer Optional Default: `20`

settingsIdentifier string Optional

Filter service mappings by the linked settings identifier

Header parameters

Harness-Account string Required

Account Identifier

Responses

200

Mappings list

application/json

pageNumber integer Optional

pageSize integer Optional

totalElements integer Optional

totalPages integer Optional

500

Error Response body

get/v1/artifact-tracker/service-mappings

```
GET /api/v1/artifact-tracker/service-mappings HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "artifactPath": "text",
   "artifactRegistry": "text",
   "createdAt": 1,
   "dockerConnectorRefOverride": "text",
   "gitConnectorRefOverride": "text",
   "gitProviderTypeOverride": "THIRD_PARTY",
   "identifier": "text",
   "k8sConnectorRefOverride": "text",
   "k8sNamespaceOverride": "text",
   "lastUpdatedAt": 1,
   "serviceOrgIdentifier": "text",
   "serviceProjectIdentifier": "text",
   "serviceRef": "text",
   "settingsIdentifier": "text",
   "ticketConnectorRefOverride": "text",
   "ticketRegexOverride": "text",
   "useSemanticVersionOverride": true
  }
 ],
 "pageNumber": 1,
 "pageSize": 1,
 "totalElements": 1,
 "totalPages": 1
}
```
### Create a service mappingDirect link to heading(post-v1-artifact-tracker-service-mappings)

post

Body

artifactPath string Required

artifactRegistry string Optional

dockerConnectorRefOverride string Optional

Docker/container registry connector reference.

gitConnectorRefOverride string Optional

Optional override for the linked settings' default git connector. Required only when the linked settings has no defaultGitConnectorRef.

gitProviderTypeOverride string · enum Optional

Which git provider the changeset pipeline clones from. HARNESS\_CODE clones a Harness Code repository and needs no connector. THIRD\_PARTY clones through the configured git connector. Defaults to THIRD\_PARTY when unset.

Possible values:

identifier string Optional

Optional human-readable identifier. Auto-generated from serviceRef, registry, and artifactPath if omitted.

k8sConnectorRefOverride string Optional

k8sNamespaceOverride string Optional

serviceOrgIdentifier string Optional

Organization of the referenced CD service. Empty means the service lives in the same scope as this mapping.

serviceProjectIdentifier string Optional

Project of the referenced CD service. Requires serviceOrgIdentifier. Empty means the service is not project-scoped.

serviceRef string Optional

settingsIdentifier string Required

Identifier of the settings to link. Required.

ticketConnectorRefOverride string Optional

ticketRegexOverride string Optional

useSemanticVersionOverride boolean Optional

Override the linked settings' default semantic-versioning strategy for this mapping.

201

Mapping created

createdAt integer · int64 Optional

identifier string Required

lastUpdatedAt integer · int64 Optional

400

409

post/v1/artifact-tracker/service-mappings

```
POST /api/v1/artifact-tracker/service-mappings HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 452

{
 "artifactPath": "text",
 "artifactRegistry": "text",
 "dockerConnectorRefOverride": "text",
 "gitConnectorRefOverride": "text",
 "gitProviderTypeOverride": "THIRD_PARTY",
 "identifier": "text",
 "k8sConnectorRefOverride": "text",
 "k8sNamespaceOverride": "text",
 "serviceOrgIdentifier": "text",
 "serviceProjectIdentifier": "text",
 "serviceRef": "text",
 "settingsIdentifier": "text",
 "ticketConnectorRefOverride": "text",
 "ticketRegexOverride": "text",
 "useSemanticVersionOverride": true
}
```
```
{
 "artifactPath": "text",
 "artifactRegistry": "text",
 "createdAt": 1,
 "dockerConnectorRefOverride": "text",
 "gitConnectorRefOverride": "text",
 "gitProviderTypeOverride": "THIRD_PARTY",
 "identifier": "text",
 "k8sConnectorRefOverride": "text",
 "k8sNamespaceOverride": "text",
 "lastUpdatedAt": 1,
 "serviceOrgIdentifier": "text",
 "serviceProjectIdentifier": "text",
 "serviceRef": "text",
 "settingsIdentifier": "text",
 "ticketConnectorRefOverride": "text",
 "ticketRegexOverride": "text",
 "useSemanticVersionOverride": true
}
```
### Get a service mapping by identifierDirect link to heading(get-v1-artifact-tracker-service-mappings-identifier)

Path parameters

Mapping found

404

get/v1/artifact-tracker/service-mappings/\{identifier\}

```
GET /api/v1/artifact-tracker/service-mappings/{identifier} HTTP/1.1
Harness-Account: text
Accept: */*
```
### Update a service mappingDirect link to heading(put-v1-artifact-tracker-service-mappings-identifier)

put

artifactPath string Optional

Mapping updated

put/v1/artifact-tracker/service-mappings/\{identifier\}

```
PUT /api/v1/artifact-tracker/service-mappings/{identifier} HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 432

{
 "artifactPath": "text",
 "artifactRegistry": "text",
 "dockerConnectorRefOverride": "text",
 "gitConnectorRefOverride": "text",
 "gitProviderTypeOverride": "THIRD_PARTY",
 "k8sConnectorRefOverride": "text",
 "k8sNamespaceOverride": "text",
 "serviceOrgIdentifier": "text",
 "serviceProjectIdentifier": "text",
 "serviceRef": "text",
 "settingsIdentifier": "text",
 "ticketConnectorRefOverride": "text",
 "ticketRegexOverride": "text",
 "useSemanticVersionOverride": true
}
```
### Delete a service mappingDirect link to heading(delete-v1-artifact-tracker-service-mappings-identifier)

delete

204

Mapping deleted

```
No content
```
delete/v1/artifact-tracker/service-mappings/\{identifier\}

```
DELETE /api/v1/artifact-tracker/service-mappings/{identifier} HTTP/1.1
Harness-Account: text
Accept: */*
```
### List artifact tags produced under a given service mappingDirect link to heading(get-v1-artifact-tracker-service-mappings-identifier-tags)

Returns a paginated list of artifact tags \(strings\) linked to the given service mapping, ordered newest first. Empty list if no artifacts have been ingested for this mapping yet.

Service mapping identifier

Tags list

Paginated list of distinct artifact tags for a service mapping, ordered newest first.

get/v1/artifact-tracker/service-mappings/\{identifier\}/tags

```
GET /api/v1/artifact-tracker/service-mappings/{identifier}/tags HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "artifactPath": "text",
   "branch": "text",
   "commitSha": "text",
   "registry": "text",
   "repoName": "text",
   "tag": "text"
  }
 ],
 "pageNumber": 1,
 "pageSize": 1,
 "totalElements": 1,
 "totalPages": 1
}
```
### List distinct service refs from service mappings under the current scopeDirect link to heading(get-v1-artifact-tracker-service-refs)

Returns a paginated list of `{id, serviceRef}` pairs — one per service mapping under the requested scope. Consumers pick a `serviceRef` from the list and use the corresponding `id` to fetch tags via `/v1/artifact-tracker/service-mappings/{identifier}/tags`.

Service refs list

get/v1/artifact-tracker/service-refs

```
GET /api/v1/artifact-tracker/service-refs HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "id": "text",
   "identifier": "text",
   "serviceOrgIdentifier": "text",
   "serviceProjectIdentifier": "text",
   "serviceRef": "text"
  }
 ],
 "pageNumber": 1,
 "pageSize": 1,
 "totalElements": 1,
 "totalPages": 1
}
```
### List artifact tracker settings for scopeDirect link to heading(get-v1-artifact-tracker-settings)

Settings list

get/v1/artifact-tracker/settings

```
GET /api/v1/artifact-tracker/settings HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "createdAt": 1,
   "defaultDockerConnectorRef": "text",
   "defaultGitConnectorRef": "text",
   "defaultGitProviderType": "THIRD_PARTY",
   "defaultK8sConnectorRef": "text",
   "defaultK8sNamespace": "text",
   "defaultTicketConnectorRef": "text",
   "defaultTicketRegex": "text",
   "defaultUseSemanticVersion": true,
   "identifier": "text",
   "lastUpdatedAt": 1,
   "name": "text"
  }
 ],
 "pageNumber": 1,
 "pageSize": 1,
 "totalElements": 1,
 "totalPages": 1
}
```
### Create artifact tracker settingsDirect link to heading(post-v1-artifact-tracker-settings)

defaultDockerConnectorRef string Optional

defaultGitConnectorRef string Optional

defaultGitProviderType string · enum Optional

defaultK8sConnectorRef string Optional

defaultK8sNamespace string Optional

defaultTicketConnectorRef string Optional

defaultTicketRegex string Optional

defaultUseSemanticVersion boolean Optional

Enable semantic-version-aware previous-artifact resolution by default for mappings linked to this settings.

name string Required

Human-readable name for the settings.

Settings created

post/v1/artifact-tracker/settings

```
POST /api/v1/artifact-tracker/settings HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 298

{
 "defaultDockerConnectorRef": "text",
 "defaultGitConnectorRef": "text",
 "defaultGitProviderType": "THIRD_PARTY",
 "defaultK8sConnectorRef": "text",
 "defaultK8sNamespace": "text",
 "defaultTicketConnectorRef": "text",
 "defaultTicketRegex": "text",
 "defaultUseSemanticVersion": true,
 "identifier": "text",
 "name": "text"
}
```
```
{
 "createdAt": 1,
 "defaultDockerConnectorRef": "text",
 "defaultGitConnectorRef": "text",
 "defaultGitProviderType": "THIRD_PARTY",
 "defaultK8sConnectorRef": "text",
 "defaultK8sNamespace": "text",
 "defaultTicketConnectorRef": "text",
 "defaultTicketRegex": "text",
 "defaultUseSemanticVersion": true,
 "identifier": "text",
 "lastUpdatedAt": 1,
 "name": "text"
}
```
### Get artifact tracker settings by identifierDirect link to heading(get-v1-artifact-tracker-settings-identifier)

Settings found

get/v1/artifact-tracker/settings/\{identifier\}

```
GET /api/v1/artifact-tracker/settings/{identifier} HTTP/1.1
Harness-Account: text
Accept: */*
```
### Create or update artifact tracker settingsDirect link to heading(put-v1-artifact-tracker-settings-identifier)

Settings saved

put/v1/artifact-tracker/settings/\{identifier\}

```
PUT /api/v1/artifact-tracker/settings/{identifier} HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 278

{
 "defaultDockerConnectorRef": "text",
 "defaultGitConnectorRef": "text",
 "defaultGitProviderType": "THIRD_PARTY",
 "defaultK8sConnectorRef": "text",
 "defaultK8sNamespace": "text",
 "defaultTicketConnectorRef": "text",
 "defaultTicketRegex": "text",
 "defaultUseSemanticVersion": true,
 "name": "text"
}
```
### Delete artifact tracker settingsDirect link to heading(delete-v1-artifact-tracker-settings-identifier)

Settings deleted

delete/v1/artifact-tracker/settings/\{identifier\}

```
DELETE /api/v1/artifact-tracker/settings/{identifier} HTTP/1.1
Harness-Account: text
Accept: */*
```
### List artifacts for a scopeDirect link to heading(get-v1-artifacts)

page integer Optional

Page number \(starts at 0\)

Default: `0`

size integer Optional

How many results to return per page

Default: `20`

registry string Optional

Show only artifacts from this registry

Show only artifacts with this path or image name

tag string Optional

Show only artifacts with this tag or version

service string Optional

Show only artifacts linked to this service

commitSha string Optional

Show only artifacts built from this commit

serviceMappingId string Optional

Artifact list

403

get/v1/artifacts

```
GET /api/v1/artifacts HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "artifactPath": "text",
   "buildPipeline": {
    "branch": "text",
    "buildPlanExecutionId": "text",
    "commitSha": "text",
    "orgId": "text",
    "pipelineIdentifier": "text",
    "projectId": "text",
    "repoName": "text"
   },
   "changesets": [
    {
     "fromArtifactTag": "text",
     "id": "text",
     "toArtifactTag": "text"
    }
   ],
   "createdAt": 1,
   "id": "text",
   "registry": "text",
   "releases": [
    {
     "id": "text",
     "identifier": "text",
     "name": "text",
     "orgIdentifier": "text",
     "projectIdentifier": "text",
     "status": "text"
    }
   ],
   "serviceRef": "text",
   "tag": "text"
  }
 ],
 "pageNumber": 1,
 "pageSize": 1,
 "totalElements": 1,
 "totalPages": 1
}
```
### Distinct filter options \(facets\) for a scope's artifactsDirect link to heading(get-v1-artifacts-facets)

Filter options by the artifact registry

Filter options by the artifact path

Filter options by the artifact tag

Filter options by the artifact service

Filter facets for the scope's artifacts

artifactPaths string\[\]Optional

registries string\[\]Optional

services string\[\]Optional

tags string\[\]Optional

get/v1/artifacts/facets

```
GET /api/v1/artifacts/facets HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "artifactPaths": [
  "text"
 ],
 "registries": [
  "text"
 ],
 "services": [
  "text"
 ],
 "tags": [
  "text"
 ]
}
```
### List service mappings \(with artifacts\) each enriched with its latest artifactDirect link to heading(get-v1-artifacts-latest-per-service)

Service-grouped artifact list

get/v1/artifacts/latest-per-service

```
GET /api/v1/artifacts/latest-per-service HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "artifactPath": "text",
   "artifactRegistry": "text",
   "latestArtifact": {
    "artifactPath": "text",
    "buildPipeline": {
     "branch": "text",
     "buildPlanExecutionId": "text",
     "commitSha": "text",
     "orgId": "text",
     "pipelineIdentifier": "text",
     "projectId": "text",
     "repoName": "text"
    },
    "changesets": [
     {
      "fromArtifactTag": "text",
      "id": "text",
      "toArtifactTag": "text"
     }
    ],
    "createdAt": 1,
    "id": "text",
    "registry": "text",
    "releases": [
     {
      "id": "text",
      "identifier": "text",
      "name": "text",
      "orgIdentifier": "text",
      "projectIdentifier": "text",
      "status": "text"
     }
    ],
    "serviceRef": "text",
    "tag": "text"
   },
   "serviceMappingId": "text",
   "serviceRef": "text"
  }
 ],
 "pageNumber": 1,
 "pageSize": 1,
 "totalElements": 1,
 "totalPages": 1
}
```
### List changesetsDirect link to heading(get-v1-changesets)

releaseId string Optional

sha string Optional

ticketKey string Optional

Changeset list

get/v1/changesets

```
GET /api/v1/changesets HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "artifactPath": "text",
   "commitCount": 1,
   "createdAt": 1,
   "errorMessage": "text",
   "fromArtifactTag": "text",
   "id": "text",
   "lastUpdatedAt": 1,
   "pipelineExecutionId": "text",
   "registry": "text",
   "serviceRef": "text",
   "status": "PENDING",
   "toArtifactTag": "text"
  }
 ],
 "pageNumber": 1,
 "pageSize": 1,
 "totalElements": 1,
 "totalPages": 1
}
```
### Distinct filter options \(facets\) for changesetsDirect link to heading(get-v1-changesets-facets)

Filter facets for changesets

get/v1/changesets/facets

```
GET /api/v1/changesets/facets HTTP/1.1
Harness-Account: text
Accept: */*
```
### Edit a changeset's from/to tagsDirect link to heading(patch-v1-changesets-changesetid)

patch

changesetId string Required

fromArtifactTag string Optional

toArtifactTag string Optional

Updated changeset

commitCount integer Optional

errorMessage string Optional

fromArtifactTag string Required

id string Required

pipelineExecutionId string Optional

status string · enum Required Possible values:

toArtifactTag string Required

patch/v1/changesets/\{changesetId\}

```
PATCH /api/v1/changesets/{changesetId} HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 49

{
 "fromArtifactTag": "text",
 "toArtifactTag": "text"
}
```
```
{
 "artifactPath": "text",
 "commitCount": 1,
 "createdAt": 1,
 "errorMessage": "text",
 "fromArtifactTag": "text",
 "id": "text",
 "lastUpdatedAt": 1,
 "pipelineExecutionId": "text",
 "registry": "text",
 "serviceRef": "text",
 "status": "PENDING",
 "toArtifactTag": "text"
}
```
### List commits \(with tickets\) for a changesetDirect link to heading(get-v1-changesets-changesetid-commits)

When set, the changeset is read through the release's link instead of the caller's exact org/project scope, so a changeset recorded at a parent scope \(account/org service mapping\) is visible from the release that references it.

Changeset commit list

get/v1/changesets/\{changesetId\}/commits

```
GET /api/v1/changesets/{changesetId}/commits HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "authorDate": 1,
   "authorEmail": "text",
   "authorName": "text",
   "committerDate": 1,
   "committerEmail": "text",
   "committerName": "text",
   "id": "text",
   "message": "text",
   "parentShas": [
    "text"
   ],
   "repoName": "text",
   "sha": "text",
   "tickets": [
    {
     "key": "text",
     "source": "text",
     "type": "text",
     "url": "text"
    }
   ],
   "url": "text"
  }
 ],
 "pageNumber": 1,
 "pageSize": 1,
 "totalElements": 1,
 "totalPages": 1
}
```
### Retry a changeset's pipelineDirect link to heading(post-v1-changesets-changesetid-retry)

202

Retry accepted; pipeline queued

post/v1/changesets/\{changesetId\}/retry

```
POST /api/v1/changesets/{changesetId}/retry HTTP/1.1
Harness-Account: text
Accept: */*
```
| [Previous Tasks](../../release-orchestration/api-reference/tasks.md) | [Next Process Executions](../../release-orchestration/api-reference/process-executions.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.