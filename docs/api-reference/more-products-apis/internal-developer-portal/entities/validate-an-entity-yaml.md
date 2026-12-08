---
title: "validate-an-entity-yaml"
path: /api-reference/more-products-apis/internal-developer-portal/entities/validate-an-entity-yaml.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Validate an Entity .

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Entity Validate Request Body

yaml string Optional

Responses

201

List of Entity Validate response body

application/json

Entity Validate Response Body

is\_valid boolean Optional

is\_not\_supported boolean Optional

post/v1/entities/validate-yaml

```
POST /v1/entities/validate-yaml HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 110

{
 "yaml": "text",
 "git_details": {
  "repo_name": "text",
  "file_path": "text",
  "branch": "text",
  "is_default_branch": true
 }
}
```
```
[
 {
  "is_valid": true,
  "entity_metadata": {
   "identifier": "text",
   "entity_ref": "text",
   "scope": {
    "account_Identifier": "text",
    "org_Identifier": "text",
    "project_Identifier": "text"
   }
  },
  "validation_error_metadata": {
   "error_message": "text",
   "hint": "text",
   "explanation": "text"
  },
  "is_not_supported": true
 }
]
```
| [Previous Update GitMetadata for Remote Entities](../../../../api-reference/more-products-apis/internal-developer-portal/entities/update-gitmetadata-for-remote-entities.md) | [Next Entities V2](../../../../api-reference/more-products-apis/internal-developer-portal/entities-v2.md) |

Last updated 3 minutes ago

Was this helpful?