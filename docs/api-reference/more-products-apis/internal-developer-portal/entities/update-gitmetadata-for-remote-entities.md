---
title: "update-gitmetadata-for-remote-entities"
path: /api-reference/more-products-apis/internal-developer-portal/entities/update-gitmetadata-for-remote-entities.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update GitMetadata for Remote Entities

put

Authorizations

Path parameters

scope string Required

Scope

kind string Required

Kind

identifier string Required

Identifier

Query parameters

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

connector\_ref string Optional

Harness connector id used for entity CRUD operations

repo\_name string Optional

Name of the repository.

file\_path string Optional

File path of the entity in the repository.

branch\_name string Optional

Name of the branch.

Responses

200

Default response for Save/Edit operations

application/json

status string Required

put/v1/entities/git-metadata/\{scope\}/\{kind\}/\{identifier\}

```
PUT /v1/entities/git-metadata/{scope}/{kind}/{identifier} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 83

{
 "connector_ref": "text",
 "repo_name": "text",
 "file_path": "text",
 "branch_name": "text"
}
```
```
{
 "status": "text"
}
```
| [Previous Sync Catalog Entites as Harness Entities](../../../../api-reference/more-products-apis/internal-developer-portal/entities/sync-catalog-entites-as-harness-entities.md) | [Next Validate an Entity YAML](../../../../api-reference/more-products-apis/internal-developer-portal/entities/validate-an-entity-yaml.md) |

Last updated 3 minutes ago

Was this helpful?