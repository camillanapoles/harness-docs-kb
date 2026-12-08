---
title: "resolve-field-mappings-for-an-entity"
path: /api-reference/more-products-apis/internal-developer-portal/entity-links/resolve-field-mappings-for-an-entity.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Path parameters

scope string Required

Entity scope in dot-separated format \(e.g. account.org.project\)

kind string Required

Entity kind \(e.g. component, workflow\)

identifier string Required

Entity identifier

Query parameters

accountIdentifier string Required

Account identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Resolved field mappings response

application/json

post/v1/entity-links/resolve/\{scope\}/\{kind\}/\{identifier\}

```
POST /v1/entity-links/resolve/{scope}/{kind}/{identifier}?accountIdentifier=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 63

{
 "fieldMappings": [
  {
   "input": "text",
   "entityFieldSource": "text"
  }
 ]
}
```
```
{
 "resolvedValues": [
  {
   "input": "text",
   "value": "text"
  }
 ]
}
```
| [Previous Get entity links by integration](../../../../api-reference/more-products-apis/internal-developer-portal/entity-links/get-entity-links-by-integration.md) | [Next Entity Refs Lookup](../../../../api-reference/more-products-apis/internal-developer-portal/entity-refs-lookup.md) |

Last updated 3 minutes ago

Was this helpful?