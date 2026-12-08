---
title: "get-entity-link-configuration"
path: /api-reference/more-products-apis/internal-developer-portal/entity-links/get-entity-link-configuration.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Path parameters

scope string Required

Entity scope in dot-separated format \(e.g. account.org.project\)

kind string Required

Entity kind \(e.g. workflow\)

identifier string Required

Entity identifier

Query parameters

accountIdentifier string Required

Account identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Entity link response

application/json

404

No link found for this entity

get/v1/entity-links/\{scope\}/\{kind\}/\{identifier\}

```
GET /v1/entity-links/{scope}/{kind}/{identifier}?accountIdentifier=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "entityLink": {
  "entityRef": "text",
  "scopes": [
   "text"
  ],
  "targets": [
   {
    "entityKind": "text",
    "entityType": "text",
    "entityIdentifiers": [
     "text"
    ]
   }
  ],
  "entityIdentifiers": [
   "text"
  ],
  "fieldMappings": [
   {
    "input": "text",
    "entityFieldSource": "text"
   }
  ],
  "integrations": [
   {
    "identifier": "text",
    "orgIdentifier": "text",
    "projectIdentifier": "text"
   }
  ]
 }
}
```
| [Previous Create an entity link](../../../../api-reference/more-products-apis/internal-developer-portal/entity-links/create-an-entity-link.md) | [Next Update entity link configuration](../../../../api-reference/more-products-apis/internal-developer-portal/entity-links/update-entity-link-configuration.md) |

Last updated 2 minutes ago

Was this helpful?