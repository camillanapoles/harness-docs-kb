---
title: "export-flags"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/export-flags.md
depth: 4
in_degree: 6
out_degree: 5
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to export all feature flag names that have not received any impressions from a specific date in a given environment and workspace.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.
- Make sure you have the workspace name and environment name associated with your feature flags and segments.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `workspace_name`: Name of your workspace.
- `environment_name`: Name of the environment.
- `cutoffDate`: Set this variable as Epoch time.

Run this script using Python 3 from your local machine or preferred development environment.

```python
from splitapiclient.main import get_client

#############################################
workspaceName="Default"
environmentName="Production"
cutoffDate = 1633114468000
#############################################

client = get_client({'apikey': 'ADMIN API KEY'})
ws = client.workspaces.find(workspaceName)
env = client.environments.find(environmentName, ws.id)
for splitDef in client.split_definitions.list(env.id, ws.id):
  if splitDef._lastTrafficReceivedAt<cutoffDate:
    print(splitDef._name, splitDef._lastTrafficReceivedAt)
```
## Next stepsDirect link to heading(next-steps)
- Go to [Delete a list of feature flags and flag definitions](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/delete-list.md) to delete flags and their definitions.
- Go to [Get a list of feature flags with rollout status](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/get-list.md) to list flags with their rollout status.

| [Previous Export a list of tags for feature flags and segments](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/extract-list.md) | [Next Fetch a list of all feature flag users](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/fetch-list.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.