---
title: "add-targeting-rule"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/add-targeting-rule.md
depth: 4
in_degree: 5
out_degree: 5
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to add targeting rules to an existing feature flag.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `workspaceName`: The name of the workspace. If you only have one workspace, use the Default workspace.
- `environmentName`: The name of the environment.
- `splitName`: The name of the feature flag.

Run this script using Python 3 from your local machine or preferred development environment. This example adds two targeting rules.

```python
from splitapiclient.main import get_client

############################################
workspaceName = "Default"
environmentName = "Production"
splitName = "clients_on"
############################################

client = get_client({'apikey': 'ADMIN API KEY'})
ws = client.workspaces.find(workspaceName)
env = client.environments.find(environmentName, ws.id)
splitDef = client.split_definitions.find(splitName, env.id, ws.id)

trs = []
for tr in splitDef._treatments:
  trs.append(tr.export_dict())
rls = []
for rl in splitDef._rules:
  rls.append(rl.export_dict())
drls = []
for drl in splitDef._default_rule:
  drls.append(drl.export_dict())
rls.append({"buckets": [{"treatment": "on","size": 100}],"condition": {"matchers": [{"attribute":"userGroup", "type": "MATCHES_STRING","string": "employees"}], "combiner": "AND"}})
splitDefinition = {"treatments": trs,"defaultTreatment": splitDef._default_treatment, "rules": rls, "defaultRule": drls}
splitDef.update_definition(splitDefinition)
```
## Next stepsDirect link to heading(next-steps)
- Go to [Copy and overwrite feature flag definitions between environments](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/copy-flag-definition.md) to copy flag definitions between environments.
- Go to [Export all feature flag definition JSON structures](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/export-flag-definitions.md) to export flag definitions as JSON.

| [Previous Delete thousands of keys in a segment](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/delete-keys.md) | [Next Get a list of feature flags with rollout status](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/get-list.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.