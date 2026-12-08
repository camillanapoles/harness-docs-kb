---
title: "get-entities-by-refs"
path: /api-reference/more-products-apis/internal-developer-portal/entities/get-entities-by-refs.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Authorizations

Query parameters

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 · max: 100 Optional

Pagination: Number of items to return

Default: `10`

sort string Optional

Parameter on the basis of which sorting is done.

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

scopes string Optional

Filter entities on the scopes

owned\_by\_me boolean Optional

Filter entities owned by the user and the groups that the user is part of.

favorites boolean Optional

Filter entities that are marked as favorites for the user.

kind string Optional

Kinds on which the Entities are filtered.

type string Optional

Types on which the Entities are filtered.

owner string Optional

Owners on which the Entities are filtered.

lifecycle string Optional

Lifecycles on which the Entities are filtered.

Tags on which the Entities are filtered.

filter string Optional

Filter sets that get matched against each entity

resolve\_placeholders boolean Optional

This is used to return entities response with resolved placeholders

Default: `false`

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

entity\_refs string\[\]Optional

Responses

200

List of Entity response body

application/json

Entity Response Body

identifier string Required

entity\_ref string Required

orgIdentifier string Optional

org\_name string Optional

projectIdentifier string Optional

project\_name string Optional

scope string · enum Required Possible values:

referenceType string · enum Required Possible values:

created integer · int64 Optional

updated integer · int64 Optional

kind string Required

kind\_identifier string Optional

kind\_icon string Optional

name string Optional

description string Optional

tags string\[\]Optional

metadata object Optional

spec object Optional

relations object Optional

decorator string Optional

yaml string Required

governance\_metadata object Optional

OPA policy evaluation metadata. Present only when OPA governance is enabled for IDP catalog entities.

starred boolean Optional

post/v1/entities/by-refs

```
POST /v1/entities/by-refs HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 24

{
 "entity_refs": [
  "text"
 ]
}
```
```
[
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
]
```
| [Previous Get bulk field update operation status](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-bulk-field-update-operation-status.md) | [Next Get Entities Filters](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entities-filters.md) |

Last updated 2 minutes ago

Was this helpful?