---
title: "provision-idp"
path: /api-reference/more-products-apis/internal-developer-portal/provision/provision-idp.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Provision IDP for given account

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Example response

application/json

object · NamespaceResponse Optional

post/v1/provision-idp

```
POST /v1/provision-idp HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
```
{}
```
| [Previous Provision](../../../../api-reference/more-products-apis/internal-developer-portal/provision.md) | [Next Relationship Recommendations](../../../../api-reference/more-products-apis/internal-developer-portal/relationship-recommendations.md) |

Last updated 3 minutes ago

Was this helpful?