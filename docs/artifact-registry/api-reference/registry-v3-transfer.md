---
title: "registry-v3-transfer"
path: /artifact-registry/api-reference/registry-v3-transfer.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Copy resourcesDirect link to heading(post-v3-copy)

post

Copy resources

Query parameters

account\_identifier string Required

Unique identifier for the Harness account.

Body

One copy operation from a source to a target registry

Responses

200

Copied successfully

```
No content
```
default

Error response.

application/json

post/v3/copy

```
POST /api/v3/copy?account_identifier=text HTTP/1.1
Content-Type: application/json
Accept: */*
Content-Length: 126

{
 "source": {
  "versionId": "123e4567-e89b-12d3-a456-426614174000"
 },
 "target": {
  "registryId": "123e4567-e89b-12d3-a456-426614174000"
 }
}
```
| [Previous Registry V3 Firewall](../../artifact-registry/api-reference/registry-v3-firewall.md) | [Next Registry V3 System](../../artifact-registry/api-reference/registry-v3-system.md) |

Last updated 5 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

V3 transfer endpoints