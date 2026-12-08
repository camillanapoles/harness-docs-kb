---
title: "find-flags"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/find-flags.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to find all feature flags that have a dependency on a given feature flag within a specific environment and workspace.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.
- Make sure you have the workspace and environment names where your flags are defined.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `workspaceName`: Name of your workspace.
- `environmentName`: Name of the environment.
- `splitName`: The feature flag you want to check dependencies for.

Run this script using Python 3 from your local machine or preferred development environment.

```python
from splitapiclient.main import get_client

#############################################
workspaceName="Default"
environmentName="Production"
splitName = "mysplit"
#############################################

client = get_client({'apikey': 'ADMIN API KEY'})
ws = client.workspaces.find(workspaceName)
env = client.environments.find(environmentName, ws.id)

for spDef in client.split_definitions.list(env.id, ws.id):
  for rule in spDef._rules:
    if rule._condition != {}:
      for matcher in rule._condition['matchers']:
        if 'depends' in matcher:
          if matcher['depends']['splitName']==splitName:
            print ("Found dependency: "+spDef.name)
```
## Next stepsDirect link to heading(next-steps)
- Go to [Delete a list of feature flags and flag definitions](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/delete-list.md) to delete flags and their definitions.
- Go to [Get a list of feature flags with rollout status](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/get-list.md) to list flags with their rollout status.

| [Previous Examples](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples.md) | [Next Delete a list of feature flags and flag definitions](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/delete-list.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.