---
title: "semantic-search-for-tech-docs"
path: /api-reference/more-products-apis/internal-developer-portal/idp-agent-proxy/semantic-search-for-tech-docs.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

post

Authorizations

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Body

SearchTechDocsRequest

query string Required

Responses

200

OK

application/json

content string Optional

entity\_id string Optional

doc\_path string Optional

scope string Optional

kind string Optional

post/v1/tech-docs/semantic-search

```
POST /v1/tech-docs/semantic-search HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Content-Type: application/json
Accept: */*
Content-Length: 16

{
 "query": "text"
}
```
```
{
 "empty": true
}
```
| [Previous Idp Agent Proxy](../../../../api-reference/more-products-apis/internal-developer-portal/idp-agent-proxy.md) | [Next Integrations](../../../../api-reference/more-products-apis/internal-developer-portal/integrations.md) |

Last updated 3 minutes ago

Was this helpful?