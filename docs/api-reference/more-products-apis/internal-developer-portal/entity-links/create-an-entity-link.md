---
title: "create-an-entity-link"
path: /api-reference/more-products-apis/internal-developer-portal/entity-links/create-an-entity-link.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Query parameters

accountIdentifier string Required

Account identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Entity link response

application/json

post/v1/entity-links

```
POST /v1/entity-links?accountIdentifier=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 316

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
| [Previous Get entities linked to a given entity kind/type](../../../../api-reference/more-products-apis/internal-developer-portal/entity-links/get-entities-linked-to-a-given-entity-kind-type.md) | [Next Get entity link configuration](../../../../api-reference/more-products-apis/internal-developer-portal/entity-links/get-entity-link-configuration.md) |

Last updated 3 minutes ago

Was this helpful?