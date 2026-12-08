---
title: "get-entities-groups"
path: /api-reference/more-products-apis/internal-developer-portal/entities/get-entities-groups.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Get Entities Groups.

get

Authorizations

Query parameters

search\_on\_entities string Optional

This would be used to filter resources having attributes matching the search term on entities

search\_on\_groups string Optional

This would be used to filter resources having attributes matching the search term on groups

scopes string Optional

Filter entities on the scopes

kind string Optional

Kinds on which the Entities are filtered.

owned\_by\_me boolean Optional

Filter entities owned by the user and the groups that the user is part of.

favorites boolean Optional

Filter entities that are marked as favorites for the user.

type string Optional

Types on which the Entities are filtered.

owner string Optional

Owners on which the Entities are filtered.

lifecycle string Optional

Lifecycles on which the Entities are filtered.

tags string Optional

Tags on which the Entities are filtered.

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Entities Groups response body

application/json

Entity Groups Response Body

get/v1/entities/groups

```
GET /v1/entities/groups HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "data": {
  "account": {
   "with_group": [
    {
     "org_identifier": "text",
     "org_name": "text",
     "project_identifier": "text",
     "project_name": "text",
     "group_identifier": "text",
     "group_name": "text",
     "group_description": "text",
     "group_icon": "text",
     "order": 1,
     "workflows": [
      "text"
     ],
     "total": 1,
     "entities": [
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
    }
   ],
   "without_group": [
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
  },
  "org": {
   "with_group": [
    {
     "org_identifier": "text",
     "org_name": "text",
     "project_identifier": "text",
     "project_name": "text",
     "group_identifier": "text",
     "group_name": "text",
     "group_description": "text",
     "group_icon": "text",
     "order": 1,
     "workflows": [
      "text"
     ],
     "total": 1,
     "entities": [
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
    }
   ],
   "without_group": [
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
  },
  "project": {
   "with_group": [
    {
     "org_identifier": "text",
     "org_name": "text",
     "project_identifier": "text",
     "project_name": "text",
     "group_identifier": "text",
     "group_name": "text",
     "group_description": "text",
     "group_icon": "text",
     "order": 1,
     "workflows": [
      "text"
     ],
     "total": 1,
     "entities": [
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
    }
   ],
   "without_group": [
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
  }
 },
 "count": {
  "total": 1,
  "total_owned": 1,
  "total_starred": 1,
  "account": [
   {
    "org_identifier": "text",
    "org_name": "text",
    "project_identifier": "text",
    "project_name": "text",
    "group_identifier": "text",
    "group_name": "text",
    "group_description": "text",
    "group_icon": "text",
    "order": 1,
    "workflows": [
     "text"
    ],
    "total": 1,
    "entities": [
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
   }
  ],
  "org": [
   {
    "org_identifier": "text",
    "org_name": "text",
    "groups": [
     {
      "org_identifier": "text",
      "org_name": "text",
      "project_identifier": "text",
      "project_name": "text",
      "group_identifier": "text",
      "group_name": "text",
      "group_description": "text",
      "group_icon": "text",
      "order": 1,
      "workflows": [
       "text"
      ],
      "total": 1,
      "entities": [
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
     }
    ]
   }
  ],
  "project": [
   {
    "org_identifier": "text",
    "org_name": "text",
    "project_identifier": "text",
    "project_name": "text",
    "groups": [
     {
      "org_identifier": "text",
      "org_name": "text",
      "project_identifier": "text",
      "project_name": "text",
      "group_identifier": "text",
      "group_name": "text",
      "group_description": "text",
      "group_icon": "text",
      "order": 1,
      "workflows": [
       "text"
      ],
      "total": 1,
      "entities": [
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
     }
    ]
   }
  ]
 }
}
```
| [Previous Get Entities Filters By Query](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entities-filters-by-query.md) | [Next Get Entities Kinds](../../../../api-reference/more-products-apis/internal-developer-portal/entities/get-entities-kinds.md) |

Last updated 2 minutes ago

Was this helpful?