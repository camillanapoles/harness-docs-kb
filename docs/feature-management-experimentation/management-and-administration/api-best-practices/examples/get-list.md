---
title: "get-list"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/get-list.md
depth: 4
in_degree: 8
out_degree: 5
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to retrieve a list of feature flag names and their status for a given workspace.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `workspaceName`: The name of the workspace. If you only have one workspace, use the Default workspace.

Run this script using Python 3 from your local machine or preferred development environment. This script returns a list of feature flag names and the rollout status value.

```python
from splitapiclient.main import get_client

#############################################
workspaceName="Default"
#############################################

client = get_client({'apikey': 'ADMIN API KEY'})
ws = client.workspaces.find(workspaceName)
for sp in client.splits.list(ws.id):
  if sp._rolloutStatus != {}:
    print (sp.name+", "+str(sp._rolloutStatus['name']))
```
## Next stepsDirect link to heading(next-steps)
- Go to [Export all feature flags that have not received impressions from a specific date](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/export-flags.md) to find flags that have not received impressions.
- Go to [Find feature flags dependent on a specific flag](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/find-flags.md) to find flags that depend on a specific flag.

| [Previous Add targeting rules to an existing feature flag](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/add-targeting-rule.md) | [Next Export feature flag treatments to a YAML file](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/export-treatments.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.