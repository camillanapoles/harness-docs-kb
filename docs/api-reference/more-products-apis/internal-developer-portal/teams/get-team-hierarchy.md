---
title: "get-team-hierarchy"
path: /api-reference/more-products-apis/internal-developer-portal/teams/get-team-hierarchy.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Returns the full hierarchy of Teams \(sub-teams nested to N levels\) for selecting a parent Team within the requested scope.

get

Authorizations

Query parameters

scopes string Optional

Filter entities on the scopes

include\_child\_scopes boolean Optional

Include Sub-Teams that are in the child scopes

custom boolean Optional

Filter only Custom User Groups

page integer · int32 Optional

Pagination page number strategy: Specify the page number within the paginated collection related to the number of items in each page

limit integer · int32 · max: 100 Optional

Pagination: Number of items to return

Default: `10`

sort string Optional

Parameter on the basis of which sorting is done.

search\_term string Optional

This would be used to filter resources having attributes matching the search term.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Team hierarchy response containing Teams & Sub-Teams metadata

application/json

A Team along with its nested sub-teams within the hierarchy.

identifier string Optional

entity\_ref string Optional

orgIdentifier string Optional

org\_name string Optional

projectIdentifier string Optional

project\_name string Optional

scope string · enum Optional Possible values:

referenceType string · enum Optional Possible values:

created integer · int64 Optional

updated integer · int64 Optional

kind\_identifier string Optional

kind\_icon string Optional

type string Optional

name string Optional

description string Optional

owner string Optional

tags string\[\]Optional

metadata object Optional

spec object Optional

relations object Optional

decorator string Optional

get/v1/teams/hierarchy

```
GET /v1/teams/hierarchy HTTP/1.1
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
  "kind_identifier": "text",
  "kind_icon": "text",
  "type": "text",
  "name": "text",
  "description": "text",
  "owner": "text",
  "tags": [
   "text"
  ],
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
  "children": [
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
    "kind_identifier": "text",
    "kind_icon": "text",
    "type": "text",
    "name": "text",
    "description": "text",
    "owner": "text",
    "tags": [
     "text"
    ],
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
    "children": [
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
      "kind_identifier": "text",
      "kind_icon": "text",
      "type": "text",
      "name": "text",
      "description": "text",
      "owner": "text",
      "tags": [
       "text"
      ],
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
      "children": "[Circular Reference]"
     }
    ]
   }
  ]
 }
]
```
| [Previous Teams](../../../../api-reference/more-products-apis/internal-developer-portal/teams.md) | [Next Get entities owned by a team](../../../../api-reference/more-products-apis/internal-developer-portal/teams/get-entities-owned-by-a-team.md) |

Last updated 2 minutes ago

Was this helpful?