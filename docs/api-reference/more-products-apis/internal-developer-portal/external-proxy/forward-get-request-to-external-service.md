---
title: "forward-get-request-to-external-service"
path: /api-reference/more-products-apis/internal-developer-portal/external-proxy/forward-get-request-to-external-service.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Proxies GET requests to configured external endpoints with header filtering and authentication

get

Authorizations

Path parameters

endpoint string Required

The proxy endpoint path \(e.g., my-api/users\)

Pattern: `.+`

Header parameters

Harness-Account string Optional

Identifier field of the account the resource is scoped to. This is required for Authorization methods other than the x-api-key header. If you are using the x-api-key header, this can be skipped.

Responses

200

Successful response from external service

```
No content
```
400

Bad request - endpoint not configured or method not allowed

403

Forbidden - authentication failed

404

Endpoint configuration not found

500

Internal server error during proxy request

get/v1/external-proxy/\{endpoint\}

```
GET /v1/external-proxy/{endpoint} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous External Proxy](../../../../api-reference/more-products-apis/internal-developer-portal/external-proxy.md) | [Next Forward POST request to external service](../../../../api-reference/more-products-apis/internal-developer-portal/external-proxy/forward-post-request-to-external-service.md) |

Last updated 3 minutes ago

Was this helpful?