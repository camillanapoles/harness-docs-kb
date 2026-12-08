---
title: "create-integration"
path: /api-reference/more-products-apis/internal-developer-portal/integrations/create-integration.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Create integration

post

Authorizations

Path parameters

integration string Required

Integration

Query parameters

dry\_run boolean Optional

This is used if we need to dry run for integration

Default: `false`

write\_validation boolean Optional

This is used if we need to dry run write permission for integration

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

Abstract for integration request

Responses

201

Response for integration

application/json

post/v1/integrations/\{integration\}

```
POST /v1/integrations/{integration} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 26

{
 "request": {
  "type": "git"
 }
}
```
```
{
 "response": {
  "type": "git"
 }
}
```
| [Previous Get all integrations available](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/get-all-integrations-available.md) | [Next Delete integrations](../../../../api-reference/more-products-apis/internal-developer-portal/integrations/delete-integrations.md) |

Last updated 3 minutes ago

Was this helpful?