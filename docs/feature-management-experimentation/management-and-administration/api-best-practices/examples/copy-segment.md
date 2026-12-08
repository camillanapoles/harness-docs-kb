---
title: "copy-segment"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/copy-segment.md
depth: 4
in_degree: 7
out_degree: 5
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to copy segment IDs to another segment.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `sourceSegmentName`: The name of the segment you want to copy.
- `sourceWorkspaceName`: The name of the workspace containing the source segment. If you only have one workspace, use the Default workspace.
- `sourceEnvironmentName`: The name of the environment where the source segment is defined.
- `targetSegmentName`: The name of the segment you want to create or update.
- `targetWorkspaceName`: The name of the workspace where the target segment will be created. If you only have one workspace, use the Default workspace.
- `targetEnvironmentName`: The name of the environment where the target segment will be created.

Run this script using Python 3 from your local machine or preferred development environment.

## Next stepsDirect link to heading(next-steps)
- Go to [Import thousands of customer keys to an existing segment](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/import-keys.md) to import keys into a segment.
- Go to [Delete thousands of keys in a segment](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/delete-keys.md) to remove keys from a segment.

| [Previous Copy feature flag definitions between projects](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/copy-flags.md) | [Next Webhooks](../../../../feature-management-experimentation/management-and-administration/api-best-practices/webhooks.md) |

Last updated 1 month ago

Was this helpful?
```python
from splitapiclient.main import get_client

#############################################
sourceSegmentName="admin_api_test"
sourceWorkspaceName="Default"
sourceEnvironmentName="Production"
targetSegmentName = "myaccounts"
targetWorkspaceName = "Default"
targetEnvironmentName = "Production"
#############################################

client = get_client({'apikey': 'ADMIN API KEY'})
sourceWs = client.workspaces.find(sourceWorkspaceName)
sourceEnv = client.environments.find(sourceEnvironmentName, sourceWs.id)
sourceSegmentDef = client.segment_definitions.find(sourceSegmentName, sourceEnv.id, sourceWs.id)
targetWs = client.workspaces.find(targetWorkspaceName)
targetEnv = client.environments.find(targetEnvironmentName, targetWs.id)
targetSegmentDef = client.segment_definitions.find(targetSegmentName, targetEnv.id, targetWs.id)

keys = sourceSegmentDef.get_keys()
targetSegmentDef.import_keys_from_json("false", {"keys":keys,"comment":"copy keys from segment"})
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.