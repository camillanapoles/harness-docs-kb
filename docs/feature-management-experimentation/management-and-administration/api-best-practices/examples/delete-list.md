---
title: "delete-list"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/delete-list.md
depth: 4
in_degree: 5
out_degree: 4
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to delete a list of feature flags and flag definitions from all projects.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.
- Make sure you have the workspace and environment names where your flags are defined.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `feature_flags`: Update this array with the name of the feature flags you want to delete.

Run this script using Python 3 from your local machine or preferred development environment.

```python
from splitapiclient.main import get_client

#############################################
feature_flags = ['feature_flag1', 'feature_flag2', 'feature_flag3']
#############################################

client = get_client({'apikey': 'ADMIN API KEY'})

for project in client.workspaces.list():
  print("Project: "+project.name)
  for env in client.environments.list(project.id):
    print("Environment: "+env.name)
    for flagDef in client.split_definitions.list(env.id, project.id):
      for flag in feature_flags:
        if flagDef._name==flag:
          print("Feature flag: "+flagDef.name+", deleting definition")
          client.splits.remove_from_environment(flag, env.id, project.id)
  for flag in feature_flags:
    for ff in client.splits.list(project.id):
      if flag==ff._name:
        print("deleting feature flag "+flag)
        project.delete_split(flag)
```
## Next stepsDirect link to heading(next-steps)
- Go to [Find feature flags dependent on a specific flag](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/find-flags.md) to find flags that depend on a specific flag before deleting it.
- Go to [Get a list of feature flags with rollout status](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/get-list.md) to list flags with their rollout status.

| [Previous Find feature flags dependent on a specific flag](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/find-flags.md) | [Next Export a list of tags for feature flags and segments](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/extract-list.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.