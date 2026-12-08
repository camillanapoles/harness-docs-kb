---
title: "get-entity-links-by-integration"
path: /api-reference/more-products-apis/internal-developer-portal/entity-links/get-entity-links-by-integration.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

get

Path parameters

integrationIdentifier string Required

Integration config identifier

Query parameters

accountIdentifier string Required

Account identifier

orgIdentifier string Optional

Organization identifier

projectIdentifier string Optional

Project identifier

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

List of linked entity refs

application/json

string\[\]Optional

get/v1/entity-links/by-integration/\{integrationIdentifier\}

```
GET /v1/entity-links/by-integration/{integrationIdentifier}?accountIdentifier=text HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
[
 "text"
]
```
| [Previous Delete entity link](../../../../api-reference/more-products-apis/internal-developer-portal/entity-links/delete-entity-link.md) | [Next Resolve field mappings for an entity](../../../../api-reference/more-products-apis/internal-developer-portal/entity-links/resolve-field-mappings-for-an-entity.md) |

Last updated 3 minutes ago

Was this helpful?