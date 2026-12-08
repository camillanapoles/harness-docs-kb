---
title: "get-imported-entities-for-integration"
path: /api-reference/more-products-apis/internal-developer-portal/integrations/get-imported-entities-for-integration.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get catalog entities that were imported by a specific integration

get

Authorizations

Path parameters

integration-id string Required

Integration Identifier

Query parameters

org\_id string Optional

Identifier field of the organisation the resource is scoped to

project\_id string Optional

Identifier field of the project the resource is scoped to

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 Optional

Pagination: Number of items to return

sort string Optional

Parameter on the basis of which sorting is done.

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

kinds string Optional

Comma-separated list of raw entity kinds to filter by \(e.g. services,environments\)

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Response for imported entities

application/json

get/v1/integrations/\{integration-id\}/imported/entities

```
GET /v1/integrations/{integration-id}/imported/entities HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 {
  "entity": {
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
  },
  "raw_entity_details": {
   "name": "text",
   "identifier": "text",
   "action_performed": "REGISTER",
   "imported_at": 1
  }
 }
]
```
| [Previous Save discovered entities for integration](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/save-discovered-entities-for-integration.md) | [Next Get integration details for given integrationId](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/get-integration-details-for-given-integrationid.md) |

Last updated 3 minutes ago

Was this helpful?