---
title: "forward-delete-request-to-external-service"
path: /api-reference/more-products-apis/internal-developer-portal/external-proxy/forward-delete-request-to-external-service.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Proxies DELETE requests to configured external endpoints with header filtering and authentication

delete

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

204

No content - resource deleted on external service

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

delete/v1/external-proxy/\{endpoint\}

```
DELETE /v1/external-proxy/{endpoint} HTTP/1.1
Host: idp-service-68756f4666-5wf2g
Accept: */*
```
| [Previous Forward PUT request to external service](../../../../api-reference/more-products-apis/internal-developer-portal/external-proxy/forward-put-request-to-external-service.md) | [Next Forward PATCH request to external service](../../../../api-reference/more-products-apis/internal-developer-portal/external-proxy/forward-patch-request-to-external-service.md) |

Last updated 3 minutes ago

Was this helpful?