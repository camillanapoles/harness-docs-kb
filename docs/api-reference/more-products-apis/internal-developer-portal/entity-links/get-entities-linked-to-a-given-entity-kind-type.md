---
title: "get-entities-linked-to-a-given-entity-kind-type"
path: /api-reference/more-products-apis/internal-developer-portal/entity-links/get-entities-linked-to-a-given-entity-kind-type.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Query parameters

accountIdentifier string Required

Account identifier

entityKind string Required

Entity kind to filter linked entities

entityType string Required

Entity type to filter linked entities

entityRef string Required

Entity ref for scope resolution

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

List of linked entity refs

application/json

string\[\]Optional

get/v1/entity-links

```
GET /v1/entity-links?accountIdentifier=text&entityKind=text&entityType=text&entityRef=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 "text"
]
```
| [Previous Check if entity has links](../../../../api-reference/more-products-apis/internal-developer-portal/entity-links/check-if-entity-has-links.md) | [Next Create an entity link](../../../../api-reference/more-products-apis/internal-developer-portal/entity-links/create-an-entity-link.md) |

Last updated 3 minutes ago

Was this helpful?