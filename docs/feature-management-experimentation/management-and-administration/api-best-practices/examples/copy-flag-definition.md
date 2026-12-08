---
title: "copy-flag-definition"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/copy-flag-definition.md
depth: 4
in_degree: 7
out_degree: 5
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to copy feature flag definitions for a given flag in your workspace from one environment to another, and overwrite existing definitions in the target environment.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `sourceSplitName`: The name of the feature flag you want to use as the source.
- `sourceWorkspaceName`: The name of the workspace that contains the source feature flag.
- `sourceEnvironmentName`: The environment where the source feature flag is defined.
- `targetEnvironmentName`: The environment where you want to copy or apply the feature flag or related changes.

Run this script using Python 3 from your local machine or preferred development environment.

```python
from splitapiclient.main import get_client
import json

#############################################
sourceSplitName="clients"
sourceWorkspaceName="Default"
sourceEnvironmentName="Production"
targetSplitName=sourceSplitName
targetWorkspaceName=sourceWorkspaceName
targetEnvironmentName="Staging"
#############################################

client = get_client({'apikey': 'ADMIN API KEY'})
sourceWs = client.workspaces.find(sourceWorkspaceName)
sourceEnv = client.environments.find(sourceEnvironmentName, sourceWs.id)
sourceSplitDef = client.split_definitions.find(sourceSplitName, sourceEnv.id, sourceWs.id)
targetWs = client.workspaces.find(targetWorkspaceName)
targetEnv = client.environments.find(targetEnvironmentName, targetWs.id)
targetSplitDef = client.split_definitions.find(targetSplitName, targetEnv.id, targetWs.id)

trs = []
for tr in sourceSplitDef._treatments:
  trs.append(tr.export_dict())
rls = []
for rl in sourceSplitDef._rules:
  rls.append(rl.export_dict())
drls = []
for drl in sourceSplitDef._default_rule:
  drls.append(drl.export_dict())
splitDefinition = {"treatments": trs,"defaultTreatment": sourceSplitDef._default_treatment, "rules": rls, "defaultRule": drls}
targetSplitDef.update_definition(splitDefinition)
```
## Next stepsDirect link to heading(next-steps)
- Go to [Copy feature flag definitions between projects](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/copy-flags.md) to copy flag definitions between projects.
- Go to [Add targeting rules to an existing feature flag](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/add-targeting-rule.md) to add targeting rules to an existing flag.

| [Previous Fetch a list of all feature flag users](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/fetch-list.md) | [Next Create a customer attribute and update existing customer identity](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/customer-attribute.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.