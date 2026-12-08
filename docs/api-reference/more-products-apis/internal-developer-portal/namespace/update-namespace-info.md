---
title: "update-namespace-info"
path: /api-reference/more-products-apis/internal-developer-portal/namespace/update-namespace-info.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Update the corresponding customer namespace using account id.

put

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Responses

200

Example response

application/json

object · NamespaceResponse Optional

put/v1/namespace-info

```
PUT /v1/namespace-info HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 57

{
 "metadata": {
  "postgres_idp_v2_migration_completed": true
 }
}
```
```
{}
```
| [Previous Create Namespace](../../../../api-reference/more-products-apis/internal-developer-portal/namespace/create-namespace.md) | [Next Onboarding Resource](../../../../api-reference/more-products-apis/internal-developer-portal/onboarding-resource.md) |

Last updated 2 minutes ago

Was this helpful?