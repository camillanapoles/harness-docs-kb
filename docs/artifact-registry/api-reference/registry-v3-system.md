---
title: "registry-v3-system"
path: /artifact-registry/api-reference/registry-v3-system.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Get System InfoDirect link to heading(get-v3-system-info)

get

Returns system-level information for the Harness Artifact Registry, including the base registry URL for the account. Use this endpoint to discover the correct registry hostname for pulling and pushing artifacts.

Query parameters

account\_identifier string Required

Unique identifier for the Harness account.

Responses

200

Response containing system-level information for the Harness Artifact Registry

application/json

default

Error response.

get/v3/system/info

```
GET /api/v3/system/info?account_identifier=text HTTP/1.1
Accept: */*
```
```
{
 "data": {
  "registryHost": "pkg.harness.io",
  "registryUrl": "https://pkg.harness.io"
 }
}
```
| [Previous Registry V3 Transfer](../../artifact-registry/api-reference/registry-v3-transfer.md) | [Next Registry V3 Lifecycle](../../artifact-registry/api-reference/registry-v3-lifecycle.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

V3 system-level endpoints for registry configuration and discovery