---
title: "resolve-api-definition"
path: /api-reference/more-products-apis/internal-developer-portal/entities/resolve-api-definition.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Freshly resolves the spec.definition placeholder \($text, $yaml, $json\) for an API entity and returns the entity with the definition replaced by the fetched content. Supports branch names containing slashes by appending ?ref=branch-name to the $text URL.

get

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

branch\_name string Optional

Name of the branch \(for Git Experience\). If not provided, defaults to the entity's fallback branch.

load\_from\_fallback\_branch boolean Optional

Flag to load the entity from fallback branch if the specified branch is not found

Default: `true`

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Load-From-Cache string Optional

Flag to enable loading the remote entity from git cache

Default: `false`

Responses

200

Entity response body

application/json

entity\_ref string Required

org\_name string Optional

project\_name string Optional

scope string · enum Required Possible values:

referenceType string · enum Required Possible values:

created integer · int64 Optional

updated integer · int64 Optional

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

yaml string Required

governance\_metadata object Optional

OPA policy evaluation metadata. Present only when OPA governance is enabled for IDP catalog entities.

starred boolean Optional

400

Entity has no resolvable spec.definition placeholder

404

Entity not found

get/v1/entities/\{scope\}/\{kind\}/\{identifier\}/api-resolve

```
GET /v1/entities/{scope}/{kind}/{identifier}/api-resolve HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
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
| [Previous Move an Entity](../../../../api-reference/more-products-apis/internal-developer-portal/entities/move-an-entity.md) | [Next Submit a bulk field update on catalog entities](../../../../api-reference/more-products-apis/internal-developer-portal/entities/submit-a-bulk-field-update-on-catalog-entities.md) |

Last updated 3 minutes ago

Was this helpful?