---
title: "report-flags"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/report-flags.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to extract feature flag names that serve 100% treatment in the default rule, have not been changed for a specific time for a given workspace or environment, and last received impressions for a specific amount of time.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `workspaceName`: The name of the workspace.
- `environmentName`: The name of the environment.
- `LastModifiedTime`: A date used to filter feature flags based on when they were last modified. Only flags modified on or after this date will be included.
- `LastTrafficReceived`: A date used to filter feature flags based on the last time they received traffic \(impressions\). Only flags that have not received traffic since this date will be included.

Run this script using Python 3 from your local machine or preferred development environment. The script will loop through all workspaces, environments, and feature flags, and check the target dates threshold for the feature flags' last modified and last impressions received dates. The script will print out the feature flag, environment, and workspace names.

This script is useful to detect old feature flags that can be removed from the code as the feature is completely enabled or disabled and no changes done to the feature flag for certain time.

## Next stepsDirect link to heading(next-steps)
- Go to [Export all feature flags that have not received impressions from a specific date](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/export-flags.md) to export flags that have received no impressions from a specific date.
- Go to [Automated Feature Flag Cleanup](../../../../feature-management-experimentation/management-and-administration/automated-feature-flag-cleanup.md) to automate the cleanup of stale feature flags.

| [Previous Examples](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/index.md) | [Next Add user keys to the individual target section in existing feature flags](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/add-keys.md) |

Last updated 1 month ago

Was this helpful?
```python
from splitapiclient.main import get_client
import datetime

#############################################
workspaceName = "Defaults"
environmentName = "Production"
LastModifiedTime= datetime.datetime(2021, 11, 1)
LastTrafficReceived = datetime.datetime(2021, 11, 1)
#############################################

client = get_client({'apikey': 'ADMIN API KEY'})
cuttoffModifiedDate = 1000 * float(LastModifiedTime.strftime('%s'))
trafficReceivedDate = 1000 * float(LastTrafficReceived.strftime('%s'))
finalList = []

for ws in client.workspaces.list():
  for env in client.environments.list(ws.id):
    for spDef in client.split_definitions.list(env.id, ws.id):
      if spDef._lastUpdateTime<cuttoffModifiedDate:
        if spDef._lastTrafficReceivedAt>trafficReceivedDate:
          for dr in spDef._default_rule:
            if dr._size==100:
              finalList.append([ws.name, env.name, spDef.name])
              print(ws.name+", "+env.name+", "+spDef.name)
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.