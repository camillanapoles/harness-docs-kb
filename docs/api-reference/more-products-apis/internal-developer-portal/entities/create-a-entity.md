---
title: "create-a-entity"
path: /api-reference/more-products-apis/internal-developer-portal/entities/create-a-entity.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Create an Entity.

post

Authorizations

Query parameters

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

convert boolean Optional

Converts Backstage style YAML to Harness entity YAML

Default: `false`

dry\_run boolean Optional

Dry run validation of entity creation

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Entity Create Request Body

yaml string Required

Entity YAML \(to be passed as a String\).

Responses

201

Entity response body

application/json

identifier string Required

entity\_ref string Required

org\_name string Optional

project\_name string Optional

scope string · enum Required Possible values:

referenceType string · enum Required Possible values:

created integer · int64 Optional

updated integer · int64 Optional

kind string Required

kind\_identifier string Optional

kind\_icon string Optional

type string Optional

name string Optional

description string Optional

owner string Optional

tags string\[\]Optional

lifecycle string Optional

metadata object Optional

spec object Optional

relations object Optional

decorator string Optional

governance\_metadata object Optional

OPA policy evaluation metadata. Present only when OPA governance is enabled for IDP catalog entities.

starred boolean Optional

post/v1/entities

```
POST /v1/entities HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 208

{
 "yaml": "text",
 "git_details": {
  "branch_name": "text",
  "file_path": "text",
  "commit_message": "text",
  "base_branch": "text",
  "connector_ref": "text",
  "store_type": "INLINE",
  "repo_name": "text",
  "is_harness_code_repo": true
 }
}
```
```
{
 "identifier": "text",
 "entity_ref": "text",
 "orgIdentifier": "text",
 "org_name": "text",
 "projectIdentifier": "text",
 "project_name": "text",
 "scope": "ACCOUNT",
 "referenceType": "INLINE",
 "created": 1,
 "updated": 1,
 "kind": "text",
 "kind_identifier": "text",
 "kind_icon": "text",
 "type": "text",
 "name": "text",
 "description": "text",
 "owner": "text",
 "tags": [
  "text"
 ],
 "lifecycle": "text",
 "metadata": {},
 "spec": {},
 "relations": {},
 "decorator": "text",
 "git_details": {
  "branch_name": "text",
  "file_path": "text",
  "file_url": "text",
  "commit_message": "text",
  "object_id": "text",
  "base_branch": "text",
  "commit_id": "text",
  "connector_ref": "text",
  "store_type": "INLINE",
  "repo_name": "text",
  "repo_url": "text",
  "is_harness_code_repo": true
 },
 "cache_response_data": {
  "cache_state": "VALID_CACHE",
  "ttl_left": 1,
  "last_updated_at": 1,
  "is_sync_enabled": true
 },
 "entity_validity_details": {
  "is_valid": true,
  "error_messages": [
   "text"
  ]
 },
 "scorecards": {
  "average": 1,
  "scores": [
   {
    "scorecard": "text",
    "scorecard_name": "text",
    "score": 1,
    "total_checks": 1,
    "passed_checks": 1,
    "tier": {
     "tier_name": "text",
     "tier_group_identifier": "text",
     "tier_description": "text",
     "tier_icon": "text",
     "tier_colour": "text"
    }
   }
  ]
 },
 "sto_details": {
  "test_targets": [
   {
    "name": "text",
    "variant": "text",
    "scope": "text",
    "org_name": "text",
    "project_name": "text"
   }
  ]
 },
 "yaml": "text",
 "governance_metadata": {},
 "starred": true,
 "status": [
  {
   "type": "text",
   "level": "text",
   "message": "text"
  }
 ],
 "groups": [
  {
   "org_identifier": "text",
   "org_name": "text",
   "project_identifier": "text",
   "project_name": "text",
   "scope": "ACCOUNT",
   "group_identifier": "text",
   "group_name": "text",
   "group_description": "text",
   "group_icon": "text"
  }
 ]
}
```
| [Previous Get Entities](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entities.md) | [Next Create an EntityVersion](../../../../api-reference/more-products-apis/internal-developer-portal/entities/create-an-entityversion.md) |

Last updated 2 minutes ago

Was this helpful?