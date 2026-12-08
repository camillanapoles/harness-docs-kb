---
title: "get-paginated-entities-associated-with-an-entity"
path: /api-reference/more-products-apis/internal-developer-portal/entities/get-paginated-entities-associated-with-an-entity.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Returns a paginated list of entities that are associated with the specified entity via the given relation types

get

Path parameters

kind string Required

The entity kind \(e.g. system\)

identifier string Required

The entity identifier

Query parameters

relations string Optional

Comma-separated relation types to fetch associations for \(e.g. hasPart,ownerOf\)

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 · max: 100 Optional

Pagination: Number of items to return

Default: `10`

sort string Optional

Parameter on the basis of which sorting is done.

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

owned\_by\_me boolean Optional

Filter associated entities owned by the user and the groups that the user is part of

favorites boolean Optional

Filter associated entities that are marked as favorites for the user

association\_kind string Optional

Kinds on which the associated entities are filtered

type string Optional

Types on which the associated entities are filtered

owner string Optional

Owners on which the associated entities are filtered

lifecycle string Optional

Lifecycles on which the associated entities are filtered

Tags on which the associated entities are filtered

filter string Optional

Filter sets that get matched against each associated entity

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

List of Entity response body

application/json

Entity Response Body

entity\_ref string Required

org\_name string Optional

project\_name string Optional

scope string · enum Required Possible values:

referenceType string · enum Required Possible values:

created integer · int64 Optional

updated integer · int64 Optional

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

get/v1/entities/\{kind\}/\{identifier\}/associations

```
GET /v1/entities/{kind}/{identifier}/associations HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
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
| [Previous Get Entities Kinds](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entities-kinds.md) | [Next Get Entity Content](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entity-content.md) |

Last updated 2 minutes ago

Was this helpful?