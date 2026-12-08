---
title: "promotion"
path: /release-orchestration/api-reference/promotion.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### List catalogsDirect link to heading(get-v1-catalogs)

get

Query parameters

orgIdentifier string Optional

Organisation Identifier

projectIdentifier string Optional

Project Identifier

page integer Optional Default: `0`

size integer Optional Default: `20`

Header parameters

Harness-Account string Required

Account Identifier

Responses

200

Catalog list

application/json

pageNumber integer Required

pageSize integer Required

totalElements integer Required

totalPages integer Required

400

Error Response body

403

500

get/v1/catalogs

```
GET /api/v1/catalogs HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "componentCount": 1,
   "componentCountByKind": {
    "ANY_ADDITIONAL_PROPERTY": 1
   },
   "createdAt": 1,
   "id": "text",
   "identifier": "text",
   "lastUpdatedAt": 1,
   "lastUpdatedByEmail": "text",
   "lastUpdatedByUserName": "text",
   "latestBundleVersion": 1,
   "name": "text"
  }
 ],
 "pageNumber": 1,
 "pageSize": 1,
 "totalElements": 1,
 "totalPages": 1
}
```
### Create a catalogDirect link to heading(post-v1-catalogs)

post

Creates a catalog from its YAML definition, together with the components it declares. New components start with `subscribeState` `PENDING` and are activated in the background; the response reports each component's status as stored.

Body

The number of components per catalog is limited; the error response states the limit.

yaml string Required

The catalog definition as YAML. Structure is `CatalogYaml` \(same as the JSON Schema returned by `GET /yamlSchema?entityType=CATALOG`\).

201

Catalog created

Carries component counts; the components themselves are listed by `GET /v1/catalogs/{identifier}/components`.

componentCount integer Required

createdAt integer · int64 Required

createdByEmail string Optional

createdByUserName string Optional

id string Required

identifier string Required

lastUpdatedAt integer · int64 Required

lastUpdatedByEmail string Optional

lastUpdatedByUserName string Optional

name string Required

`catalog.name` from the YAML.

The catalog definition. The catalog's components are derived from it.

409

post/v1/catalogs

```
POST /api/v1/catalogs HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 15

{
 "yaml": "text"
}
```
```
{
 "componentCount": 1,
 "componentCountByKind": {
  "ANY_ADDITIONAL_PROPERTY": 1
 },
 "createdAt": 1,
 "createdByEmail": "text",
 "createdByUserName": "text",
 "id": "text",
 "identifier": "text",
 "lastUpdatedAt": 1,
 "lastUpdatedByEmail": "text",
 "lastUpdatedByUserName": "text",
 "name": "text",
 "yaml": "text",
 "components": [
  {
   "identifier": "text",
   "lastError": "text",
   "subscribeState": "PENDING"
  }
 ]
}
```
### Get a catalogDirect link to heading(get-v1-catalogs-identifier)

Path parameters

Catalog found

404

get/v1/catalogs/\{identifier\}

```
GET /api/v1/catalogs/{identifier} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "componentCount": 1,
 "componentCountByKind": {
  "ANY_ADDITIONAL_PROPERTY": 1
 },
 "createdAt": 1,
 "createdByEmail": "text",
 "createdByUserName": "text",
 "id": "text",
 "identifier": "text",
 "lastUpdatedAt": 1,
 "lastUpdatedByEmail": "text",
 "lastUpdatedByUserName": "text",
 "name": "text",
 "yaml": "text"
}
```
### Update a catalogDirect link to heading(put-v1-catalogs-identifier)

put

Replaces the catalog YAML. Components declared in the YAML are added or updated, and components that are no longer declared are removed. New and moved components start with `subscribeState` `PENDING` and are activated in the background; saving also retries `FAILED` components. The identifier in the YAML must match the identifier in the path.

`catalog.id` in the YAML must match the identifier in the path. The number of components per catalog is limited; the error response states the limit.

Catalog updated

put/v1/catalogs/\{identifier\}

```
PUT /api/v1/catalogs/{identifier} HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 15

### Delete a catalogDirect link to heading(delete-v1-catalogs-identifier)

delete

Deletes the catalog together with its components and bundles.

204

Catalog deleted

```
No content
```
delete/v1/catalogs/\{identifier\}

```
DELETE /api/v1/catalogs/{identifier} HTTP/1.1
Harness-Account: text
Accept: */*
```
### List the bundles of a catalog, newest firstDirect link to heading(get-v1-catalogs-identifier-bundles)

Catalog identifier

Bundle list

get/v1/catalogs/\{identifier\}/bundles

```
GET /api/v1/catalogs/{identifier}/bundles HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"content": [
{
"automatic": true,
"createdAt": 1,
"createdByEmail": "text",
"createdByUserName": "text",
"fingerprint": "text",
"id": "text",
"items": [
{
"componentIdentifier": "text",
"version": {
"commitSha": "text",
"discoveredAt": 1,
"id": "text",
"key": "text",
"kind": "ARTIFACT",
"location": "text",
"metadata": {
"ANY_ADDITIONAL_PROPERTY": "anything"
},
"name": "text",
"repoRef": "text"
}
}
],
"version": 1
}
],
"pageNumber": 1,
"pageSize": 1,
"totalElements": 1,
"totalPages": 1
}
```
### Create a bundle manuallyDirect link to heading(post-v1-catalogs-identifier-bundles)

Pins one version per component. Every component of the catalog needs exactly one pick, each version must belong to that component's source, and each version key must satisfy the component's selection strategy and constraint \(M1: SemVer\). If a bundle with the same set of versions already exists, it is returned with `created: false` and status 200.

An identical bundle already existed

created boolean Required

False when an identical bundle already existed and is returned instead.

Bundle created

post/v1/catalogs/\{identifier\}/bundles

```
POST /api/v1/catalogs/{identifier}/bundles HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 58

{
"items": {
"ANY_ADDITIONAL_PROPERTY": {
"versionId": "text"
}
}
}
```
```
{
"bundle": {
"automatic": true,
"createdAt": 1,
"createdByEmail": "text",
"createdByUserName": "text",
"fingerprint": "text",
"id": "text",
"items": [
{
"componentIdentifier": "text",
"version": {
"commitSha": "text",
"discoveredAt": 1,
"id": "text",
"key": "text",
"kind": "ARTIFACT",
"location": "text",
"metadata": {
"ANY_ADDITIONAL_PROPERTY": "anything"
},
"name": "text",
"repoRef": "text"
}
}
],
"version": 1
},
"created": true
}
```
### Get a bundle by its version numberDirect link to heading(get-v1-catalogs-identifier-bundles-version)

version integer Required

Bundle version number within the catalog

Bundle found

Immutable snapshot of one version per component of a catalog.

automatic boolean Required

True when the bundle was created automatically, false when a user created it.

fingerprint string Required

Hash of the pinned set of versions. The same set always maps to the same bundle.

1, 2, 3 ... per catalog.

get/v1/catalogs/\{identifier\}/bundles/\{version\}

```
GET /api/v1/catalogs/{identifier}/bundles/{version} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"automatic": true,
"createdAt": 1,
"createdByEmail": "text",
"createdByUserName": "text",
"fingerprint": "text",
"id": "text",
"items": [
{
"componentIdentifier": "text",
"version": {
"commitSha": "text",
"discoveredAt": 1,
"id": "text",
"key": "text",
"kind": "ARTIFACT",
"location": "text",
"metadata": {
"ANY_ADDITIONAL_PROPERTY": "anything"
},
"name": "text",
"repoRef": "text"
}
}
],
"version": 1
}
```
### Compare a bundle with what an environment runs, per componentDirect link to heading(get-v1-catalogs-identifier-bundles-version-compare)

environmentId string Required

One row per component of the catalog

get/v1/catalogs/\{identifier\}/bundles/\{version\}/compare

```
GET /api/v1/catalogs/{identifier}/bundles/{version}/compare?environmentId=text HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"rows": [
{
"component": "text",
"current": "text",
"kind": "ARTIFACT",
"promoting": "text",
"state": "UNCHANGED",
"type": "HarnessCDService"
}
]
}
```
### List a catalog's componentsDirect link to heading(get-v1-catalogs-identifier-components)

Returns the components of the catalog, ordered by component identifier.

Component list

get/v1/catalogs/\{identifier\}/components

```
GET /api/v1/catalogs/{identifier}/components HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"content": [
{
"artifact": {
"artifactSourceRef": "text",
"selection": {
"constraint": "text",
"strategy": "semver"
}
},
"currentVersion": {
"commitSha": "text",
"discoveredAt": 1,
"id": "text",
"key": "text",
"kind": "ARTIFACT",
"location": "text",
"metadata": {
"ANY_ADDITIONAL_PROPERTY": "anything"
},
"name": "text",
"repoRef": "text"
},
"git": {
"branch": "text",
"connectorRef": "text",
"excludePaths": [
"text"
],
"includePaths": [
"text"
],
"provider": "harness",
"repoName": "text"
},
"id": "text",
"identifier": "text",
"kind": "ARTIFACT",
"lastError": "text",
"location": "text",
"manifest": {
"manifestRef": "text",
"selection": {
"constraint": "text",
"strategy": "semver"
}
},
"name": "text",
"service": {
"identifier": "text",
"orgIdentifier": "text",
"projectIdentifier": "text"
},
"subscribeState": "PENDING",
"type": "HarnessCDService"
}
],
"pageNumber": 1,
"pageSize": 1,
"totalElements": 1,
"totalPages": 1
}
```
### List the versions found for a componentDirect link to heading(get-v1-catalogs-identifier-components-componentidentifier-versions)

Returns the versions found for the component's source, newest first: the versions to choose from when creating a bundle. The component's selection rule is not applied to this list.

componentIdentifier string Required

The versions found for the component

The versions found for the component's source, newest first.

get/v1/catalogs/\{identifier\}/components/\{componentIdentifier\}/versions

```
GET /api/v1/catalogs/{identifier}/components/{componentIdentifier}/versions HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"content": [
{
"version": {
"commitSha": "text",
"discoveredAt": 1,
"id": "text",
"key": "text",
"kind": "ARTIFACT",
"location": "text",
"metadata": {
"ANY_ADDITIONAL_PROPERTY": "anything"
},
"name": "text",
"repoRef": "text"
}
}
],
"pageNumber": 1,
"pageSize": 1,
"totalElements": 1,
"totalPages": 1
}
```
### What a Promote phase can takeDirect link to heading(get-v1-process-executions-processexecutionid-phases-phaseidentifier-promotion-candidates)

The phase's catalogs, the bundle its environment runs for each, and the newest bundles of each catalog with the environments they were promoted to. It also says whether a bundle can be promoted into the phase right now, and why not.

processExecutionId string Required

Execution id, or the process\_execution\_id the execution APIs return.

phaseIdentifier string Required

Promotion candidates

allowed boolean Required

Whether a bundle can be promoted into the phase right now.

problems string\[\]Required

Why not, when allowed is false.

get/v1/process-executions/\{processExecutionId\}/phases/\{phaseIdentifier\}/promotion-candidates

```
GET /api/v1/process-executions/{processExecutionId}/phases/{phaseIdentifier}/promotion-candidates HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
"allowed": true,
"catalogs": [
{
"bundles": [
{
"bundleNumber": 1,
"createdAt": 1,
"createdBy": {
"email": "text",
"userName": "text"
},
"promotedTo": [
{
"environmentId": "text",
"name": "text",
"promotedAt": 1
}
]
}
],
"catalogIdentifier": "text",
"name": "text",
"runningBundleNumber": 1,
"totalBundles": 1
}
],
"environment": {
"id": "text",
"name": "text",
"ref": "text",
"type": "text"
},
"phaseIdentifier": "text",
"problems": [
"text"
]
}
```
### Promote a bundle into a Promote phaseDirect link to heading(post-v1-process-executions-processexecutionid-phases-phaseidentifier-promotions)

Runs the Promote phase's activities once with the bundle. The phase must be paused in a running execution.

bundleNumber integer Required

Bundle number within the catalog.

catalogIdentifier string Required

Catalog identifier; one of the phase's catalogs.

Promotion started

bundle integer Required

Bundle number

catalog string Required

deploymentStatus string Required

NOT\_TRACKED in M1

finishedAt integer · int64 Optional

phaseExecutionId string Required

The phase execution this promotion runs in.

releaseId string Optional

status string · enum Required Possible values:

502

post/v1/process-executions/\{processExecutionId\}/phases/\{phaseIdentifier\}/promotions

```
POST /api/v1/process-executions/{processExecutionId}/phases/{phaseIdentifier}/promotions HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 45

{
"bundleNumber": 1,
"catalogIdentifier": "text"
}
```
```
{
"bundle": 1,
"catalog": "text",
"createdAt": 1,
"createdBy": {
"email": "text",
"userName": "text"
},
"deploymentStatus": "text",
"environment": {
"id": "text",
"name": "text",
"ref": "text",
"type": "text"
},
"finishedAt": 1,
"id": "text",
"phaseExecutionId": "text",
"phaseIdentifier": "text",
"processExecutionId": "text",
"releaseId": "text",
"status": "RUNNING"
}
```
### What promoting a bundle into a Promote phase would doDirect link to heading(post-v1-process-executions-processexecutionid-phases-phaseidentifier-promotions-preview)

Runs the same checks as creating the promotion and writes nothing. Returns the version each component runs now and would run after, and whether the promotion is allowed right now. An invalid request \(unknown catalog or bundle\) is an error; a state that blocks the promotion \(a promotion is already running in the phase, the caller is not an owner\) is reported in problems.

Promotion preview

Whether creating this promotion would be accepted right now.

componentsChanged integer Required

Components whose version would change.

post/v1/process-executions/\{processExecutionId\}/phases/\{phaseIdentifier\}/promotions/preview

```
POST /api/v1/process-executions/{processExecutionId}/phases/{phaseIdentifier}/promotions/preview HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 45

```
{
 "allowed": true,
 "components": [
  {
   "component": "text",
   "current": "text",
   "kind": "ARTIFACT",
   "promoting": "text",
   "state": "UNCHANGED",
   "type": "HarnessCDService"
  }
 ],
 "componentsChanged": 1,
 "environment": {
  "id": "text",
  "name": "text",
  "ref": "text",
  "type": "text"
 },
 "problems": [
  "text"
 ]
}
```
### What a process execution can promoteDirect link to heading(get-v1-process-executions-processexecutionid-promotion-candidates)

Every catalog the execution's Promote phases take, once, with the phases that take it and its newest bundles with the environments they were promoted to. The catalogs are read from the execution's own copy of the process. Whether a phase can take a bundle right now is answered per phase by its promotion candidates.

Promotion candidates of the execution

get/v1/process-executions/\{processExecutionId\}/promotion-candidates

```
GET /api/v1/process-executions/{processExecutionId}/promotion-candidates HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "catalogs": [
  {
   "bundles": [
    {
     "bundleNumber": 1,
     "createdAt": 1,
     "createdBy": {
      "email": "text",
      "userName": "text"
     },
     "promotedTo": [
      {
       "environmentId": "text",
       "name": "text",
       "promotedAt": 1
      }
     ]
    }
   ],
   "catalogIdentifier": "text",
   "name": "text",
   "phases": [
    "text"
   ],
   "totalBundles": 1
  }
 ]
}
```
### Get what an environment runs, limited to the caller's catalogsDirect link to heading(get-v1-promotion-environments-id)

Environment found

orgIdentifier string Required

projectIdentifier string Required

type string Required

get/v1/promotion-environments/\{id\}

```
GET /api/v1/promotion-environments/{id} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "catalogs": [
  {
   "bundle": 1,
   "catalog": "text",
   "promotedAt": 1,
   "promotionId": "text"
  }
 ],
 "components": [
  {
   "catalog": "text",
   "component": "text",
   "promotedAt": 1,
   "promotionId": "text",
   "version": "text"
  }
 ],
 "id": "text",
 "identifier": "text",
 "name": "text",
 "orgIdentifier": "text",
 "projectIdentifier": "text",
 "type": "text"
}
```
### List promotions, newest firstDirect link to heading(get-v1-promotions)

processExecutionId string Optional

Release id, or the release slug the release APIs return.

phaseIdentifier string Optional

catalogIdentifier string Optional

bundleNumber integer Optional

Bundle number; requires catalogIdentifier

environmentId string Optional

status string · enum Optional Possible values:

Promotion list

get/v1/promotions

```
GET /api/v1/promotions HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "bundle": 1,
   "catalog": "text",
   "createdAt": 1,
   "createdBy": {
    "email": "text",
    "userName": "text"
   },
   "deploymentStatus": "text",
   "environment": {
    "id": "text",
    "name": "text",
    "ref": "text",
    "type": "text"
   },
   "finishedAt": 1,
   "id": "text",
   "phaseExecutionId": "text",
   "phaseIdentifier": "text",
   "processExecutionId": "text",
   "releaseId": "text",
   "status": "RUNNING"
  }
 ],
 "pageNumber": 1,
 "pageSize": 1,
 "totalElements": 1,
 "totalPages": 1
}
```
### Get a promotion with its snapshotDirect link to heading(get-v1-promotions-id)

Promotion found

get/v1/promotions/\{id\}

```
GET /api/v1/promotions/{id} HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "bundle": 1,
 "catalog": "text",
 "createdAt": 1,
 "createdBy": {
  "email": "text",
  "userName": "text"
 },
 "deploymentStatus": "text",
 "environment": {
  "id": "text",
  "name": "text",
  "ref": "text",
  "type": "text"
 },
 "finishedAt": 1,
 "id": "text",
 "phaseExecutionId": "text",
 "phaseIdentifier": "text",
 "processExecutionId": "text",
 "releaseId": "text",
 "status": "RUNNING",
 "snapshot": {
  "ANY_ADDITIONAL_PROPERTY": "anything"
 }
}
```
### List a CD service's primary artifact sourcesDirect link to heading(get-v1-services-serviceref-artifact-sources)

Returns every primary artifact source declared on the service, each marked `discoverable` when Release Management can subscribe to it \(DockerRegistry with a fixed connectorRef and imagePath\). Non-discoverable sources are still returned with a `reason`.

serviceRef string Required

Service identifier, optionally scope-qualified \(`org.payments`, `account.payments`\).

Artifact source list

get/v1/services/\{serviceRef\}/artifact-sources

```
GET /api/v1/services/{serviceRef}/artifact-sources HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "content": [
  {
   "connectorRef": "text",
   "discoverable": true,
   "identifier": "text",
   "imagePath": "text",
   "reason": "text",
   "type": "text"
  }
 ]
}
```
| [Previous Orchestration Process Blueprints](../../release-orchestration/api-reference/orchestration-process-blueprints.md) | [Next Models](../../release-orchestration/api-reference/models.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.