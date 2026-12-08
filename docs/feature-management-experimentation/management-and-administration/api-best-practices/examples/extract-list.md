---
title: "extract-list"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/extract-list.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to extract a list of tags associated with feature flags and segments.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.
- Make sure you have the tag name associated with your feature flags and segments.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.

Run this script using Python 3 from your local machine or preferred development environment.

```python
from splitapiclient.main import get_client

client = get_client({'apikey': 'ADMIN API KEY'})
print('workspace, split, segment, tag')
for ws in client.workspaces.list():
  for split in client.splits.list(ws.id):
    if split._tags is None:
      continue
    for tag in split._tags:
      print(ws.name+","+split._name+",,"+tag['name'])
  for segment in client.segments.list(ws.id):
    if segment._tags is None:
      continue
    for tag in segment._tags:
      print(ws.name+","+segment._name+",,"+tag['name'])
```
## Next stepsDirect link to heading(next-steps)
- Go to [Export all feature flags that have not received impressions from a specific date](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/export-flags.md) to find flags that have not received impressions.
- Go to [Get a list of feature flags with rollout status](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/get-list.md) to list flags with their rollout status.

| [Previous Delete a list of feature flags and flag definitions](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/delete-list.md) | [Next Export all feature flags that have not received impressions from a specific date](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/export-flags.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.