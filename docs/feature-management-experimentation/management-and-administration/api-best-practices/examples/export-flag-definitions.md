---
title: "export-flag-definitions"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/export-flag-definitions.md
depth: 4
in_degree: 7
out_degree: 5
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to export all feature flag definitions' JSON structure in all environments and workspaces to a file named `[Workspace Name]_[Environment Name]_[Split Name].json`.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `workspaceName`: The name of the workspace.
- `environmentName`: The name of the environment.
- `targetFolder`: The directory where the JSON file lives.

Run this script using Python 3 from your local machine or preferred development environment.

```python
from splitapiclient.main import get_client

#############################################
workspaceName = "Defaults"
environmentName = "Production"
targetFolder="/Users/bilalal-shahwany/Desktop/WeWork/"
#############################################

def SaveToFile(splitDefinition, splitName, workspaceName, environmentName):
  reportObj = open(targetFolder+workspaceName+"_"+environmentName+"_"+splitName+".json", "w")
  json.dump(splitDefinition, reportObj)
  reportObj.close()

ws = client.workspaces.find(workspaceName)
env = client.environments.find(environmentName, ws.id)
for splitDef in client.split_definitions.list(env.id, ws.id):
  print ("Exporting Split: "+splitDef._name)
  trs = []
  for tr in splitDef._treatments:
   trs.append(tr.export_dict())
  rls = []
  for rl in splitDef._rules:
   rls.append(rl.export_dict())
  drls = []
  for drl in splitDef._default_rule:
   drls.append(drl.export_dict())
  splitDefinition = {"treatments": trs,"defaultTreatment": splitDef._default_treatment, "rules": rls, "defaultRule": drls}
  SaveToFile(splitDefinition, splitDef._name, ws._name, env._name)
```
## Next stepsDirect link to heading(next-steps)
- Go to [Export feature flag treatments to a YAML file](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/export-treatments.md) to export flag treatments to a YAML file.
- Go to [Copy and overwrite feature flag definitions between environments](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/copy-flag-definition.md) to copy flag definitions between environments.

| [Previous Add a segment to individual targets for a group of feature flags](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/add-segment.md) | [Next Delete thousands of keys in a segment](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/delete-keys.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.