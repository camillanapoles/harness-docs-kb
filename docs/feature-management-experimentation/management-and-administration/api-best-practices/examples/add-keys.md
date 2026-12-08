---
title: "add-keys"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/add-keys.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to add user keys in the individual target section of a given treatment to an existing feature flag.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `workspaceName`: The name of the workspace.
- `environmentName`: The name of the environment.
- `SplitName`: The name of the feature flag.
- `treatmentName`: The name of the treatment.
- `userIds`: A list of user IDs \(or keys\) to be targeted.

Run this script using Python 3 from your local machine or preferred development environment. The script will determine the treatment order to use in constructing the patch request payload, and checks if an individual target section already exists for the treatment to change the JSON path accordingly.

## Next stepsDirect link to heading(next-steps)
- Go to [Import thousands of customer keys to an existing segment](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/import-keys.md) to import thousands of keys into a segment.
- Go to [Add a segment to individual targets for a group of feature flags](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/add-segment.md) to add a segment to individual targets.

| [Previous Report feature flags with 100% treatment that are unchanged for a specific time period](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/report-flags.md) | [Next Add a segment to individual targets for a group of feature flags](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/add-segment.md) |

Last updated 1 month ago

Was this helpful?
```python
from splitapiclient.main import get_client

############################################
workspaceName = "Default"
environmentName = "Production"
splitName = "clients_on"
userIds = ["user1", "user2", "user3"]
treatmentName="off"
############################################

client = get_client({'apikey': 'ADMIN API KEY'})
ws = client.workspaces.find(workspaceName)
env = client.environments.find(environmentName, ws.id)
splitDef = client.split_definitions.find(splitName, env.id, ws.id)

trs = []
for tr in splitDef._treatments:
  if tr._name == treatmentName:
    tr._keys = userIds
  trs.append(tr.export_dict())
rls = []
for rl in splitDef._rules:
  rls.append(rl.export_dict())
drls = []
for drl in splitDef._default_rule:
  drls.append(drl.export_dict())
splitDefinition = {"treatments": trs,"defaultTreatment": splitDef._default_treatment, "rules": rls, "defaultRule": drls}
splitDef.update_definition(splitDefinition)
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.