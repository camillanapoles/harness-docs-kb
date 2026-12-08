---
title: "move-an-entity"
path: /api-reference/more-products-apis/internal-developer-portal/entities/move-an-entity.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Move an Entity.

post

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

Request body for moving an entity

entity\_move\_operation\_type string · enum Required Possible values:

Responses

201

Default response for Save/Edit operations

application/json

status string Required

post/v1/entities/move/\{scope\}/\{kind\}/\{identifier\}

```
POST /v1/entities/move/{scope}/{kind}/{identifier} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 220

{
 "git_details": {
  "branch_name": "text",
  "file_path": "text",
  "commit_message": "text",
  "base_branch": "text",
  "connector_ref": "text",
  "repo_name": "text",
  "is_harness_code_repo": true
 },
 "entity_move_operation_type": "INLINE_TO_REMOTE"
}
```
```
{
 "status": "text"
}
```
| [Previous Migrate entities scope](../../../../api-reference/more-products-apis/internal-developer-portal/entities/migrate-entities-scope.md) | [Next Resolve API Definition](../../../../api-reference/more-products-apis/internal-developer-portal/entities/resolve-api-definition.md) |

Last updated 3 minutes ago

Was this helpful?