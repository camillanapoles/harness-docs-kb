---
title: "conflicts"
path: /release-orchestration/api-reference/conflicts.md
depth: 2
in_degree: 2
out_degree: 2
images_b64: 0
---
### Update Release ConflictDirect link to heading(put-conflicts-executionid)

put

Update release ID and type for a release conflict

Path parameters

executionId string Required

ID of the execution to update

Header parameters

Harness-Account string Required

Account Identifier

Body

comments string Optional

releaseId string Required

ID of the release to associate with the execution

type string · enum Required

Type of release.

Possible values:

Responses

200

Example response

application/json

success boolean Required Default: `false`

400

Error Response body

403

404

500

put/conflicts/\{executionId\}

```
PUT /api/conflicts/{executionId} HTTP/1.1
Harness-Account: text
Content-Type: application/json
Accept: */*
Content-Length: 54

{
 "comments": "text",
 "releaseId": "text",
 "type": "System"
}
```
```
{
 "executionId": "text",
 "success": false
}
```
| [Previous Orchestration Executions](../../release-orchestration/api-reference/orchestration-executions.md) | [Next Freeze](../../release-orchestration/api-reference/freeze.md) |

Last updated 9 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.