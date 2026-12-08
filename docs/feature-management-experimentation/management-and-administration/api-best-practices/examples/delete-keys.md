---
title: "delete-keys"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/delete-keys.md
depth: 4
in_degree: 6
out_degree: 5
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to delete segment keys in chunks when a segment contains thousands of user keys.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `workspaceName`: The name of the workspace. If you only have one workspace, use the Default workspace.
- `environmentName`: The name of the environment.
- `segmentName`: The name of the segment.

Run this script using Python 3 from your local machine or preferred development environment.

```python
from splitapiclient.main import get_client

#############################################
workspaceName = "Defaults"
environmentName = "Production"
segmentName = "employees"
#############################################

client = get_client({'apikey': 'ADMIN API KEY'})
ws = client.workspaces.find(workspaceName)
env = client.environments.find(environmentName, ws.id)
segDef = client.segment_definitions.find(segmentName, env.id, ws.id)

segKeys = segDef.get_keys()
cnt=0
keys = []
for key in segKeys:
  cnt = cnt + 1
  if cnt > 90:
    final = {"keys": keys, "comment":"removing 1k keys"}
    segDef.remove_keys(final)
    keys = []
    cnt = 0
  keys.append(key)
if cnt < 90:
  final = {"keys": keys, "comment":"removing 1k keys"}
  segDef.remove_keys(final)
```
## Next stepsDirect link to heading(next-steps)
- Go to [Import thousands of customer keys to an existing segment](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/import-keys.md) to import keys into a segment.
- Go to [Copy segment IDs to another segment](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/copy-segment.md) to copy keys to another segment.

| [Previous Export all feature flag definition JSON structures](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/export-flag-definitions.md) | [Next Add targeting rules to an existing feature flag](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/add-targeting-rule.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.