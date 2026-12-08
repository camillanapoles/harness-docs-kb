---
title: "check-if-entity-has-links"
path: /api-reference/more-products-apis/internal-developer-portal/entity-links/check-if-entity-has-links.md
depth: 4
in_degree: 1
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

Entity link exists check response

application/json

linked boolean Optional

Whether any catalog entities match the link's scope and target filters

matchingEntitiesCount integer · int32 Optional

Number of catalog entities that match the link filters

get/v1/entity-links/\{scope\}/\{kind\}/\{identifier\}/exists

```
GET /v1/entity-links/{scope}/{kind}/{identifier}/exists?accountIdentifier=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{
 "linked": true,
 "matchingEntitiesCount": 1
}
```
| [Previous Entity Links](../../../../api-reference/more-products-apis/internal-developer-portal/entity-links.md) | [Next Get entities linked to a given entity kind/type](../../../../api-reference/more-products-apis/internal-developer-portal/entity-links/get-entities-linked-to-a-given-entity-kind-type.md) |

Last updated 3 minutes ago

Was this helpful?