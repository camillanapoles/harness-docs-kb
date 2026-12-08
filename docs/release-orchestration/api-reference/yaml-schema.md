---
title: "yaml-schema"
path: /release-orchestration/api-reference/yaml-schema.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Get YAML SchemaDirect link to heading(get-yamlschema)

get

Returns the JSON Schema for the specified entity type. Supports entityType=PROCESS, ACTIVITY, PROCESS\_INPUT, and CATALOG.

Query parameters

orgIdentifier string Optional

Organisation Identifier

projectIdentifier string Optional

Project Identifier

entityType string · enum Required

The entity type whose YAML schema to retrieve

Possible values:

Header parameters

Harness-Account string Required

Account Identifier

Responses

200

JSON Schema for the requested entity type

application/json

A valid JSON Schema document

Other properties any Optional

400

Error Response body

403

500

get/yamlSchema

```
GET /api/yamlSchema?entityType=PROCESS HTTP/1.1
Harness-Account: text
Accept: */*
```
```
{
 "ANY_ADDITIONAL_PROPERTY": "anything"
}
```
| [Previous Reports](../../release-orchestration/api-reference/reports.md) | [Next Approvals](../../release-orchestration/api-reference/approvals.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.