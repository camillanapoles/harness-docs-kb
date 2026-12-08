---
title: "import-keys"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/import-keys.md
depth: 4
in_degree: 7
out_degree: 5
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to import user keys into an existing segment in a given environment.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `workspaceName`: The name of the workspace.
- `environmentName`: The name of the environment.
- `segmentName`: The name of the segment.

Run this script using Python 3 from your local machine or preferred development environment.

This example below demonstrates importing customer keys from a CSV file, and the script will import keys in batches of 1,000 count.

```python
from splitapiclient.main import get_client

#############################################
workspaceName = "Default"
environmentName = "Production"
segmentName = "test_24k"
sourceFile = "/Users/bilalal-shahwany/Downloads/all_keys.csv"
#############################################

client = get_client({'apikey': 'ADMIN API KEY'})
ws = client.workspaces.find(workspaceName)
env = client.environments.find(environmentName, ws.id)
segDef = client.segment_definitions.find(segmentName, env.id, ws.id)

with open(sourceFile, "r") as a_file:
  cnt=0
  keys = []
  for line in a_file:
    cnt = cnt + 1
    if cnt > 1000:
      final = {"keys": keys, "comment":"adding 1k keys"}
      print(final)
      segDef.import_keys_from_json("false", final)
      keys = []
      cnt = 0
    keys.append(line.strip())
  if cnt < 1000:
    final = {"keys":keys, "comment":"adding 1k keys"}
    segDef.import_keys_from_json("false", final)
```
## Next stepsDirect link to heading(next-steps)
- Go to [Delete thousands of keys in a segment](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/delete-keys.md) to remove keys from a segment.
- Go to [Copy segment IDs to another segment](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/copy-segment.md) to copy keys to another segment.

| [Previous Create a customer attribute and update existing customer identity](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/customer-attribute.md) | [Next Examples](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/index.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.