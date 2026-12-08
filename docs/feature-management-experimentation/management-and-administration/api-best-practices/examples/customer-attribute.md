---
title: "Adding 50 as age"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/customer-attribute.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
# Adding 50 as age
at = tp.add_identity({'key': customerKey, 'values': {'attrib456': '50'}, 'environmentId': env.id})
# Adding USA as country
at = tp.add_identity({'key': customerKey, 'values': {'attrib11': 'USA'}, 'environmentId': env.id})
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

## OverviewDirect link to heading(overview)

Use this script to create customer attributes and update existing customer keys with identity values in a given environment.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `workspaceName`: The name of the workspace.
- `environmentName`: The name of the environment.
- `trafficTypeName`: The name of the traffic type.
- `customerKey`: The name of the customer key.

Run this script using Python 3 from your local machine or preferred development environment. The script creates two attributes \(Age and Country\) and adds values for them to the given customer key.

`SaveCustomerIdentity()` wipes out any previous stored identities for the customer key. `UpdateCustomerIdentity()` only updates the identities in the call.

## Next stepsDirect link to heading(next-steps)
- Go to [Examples](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples.md) to browse more Admin API examples.
- Go to [Import thousands of customer keys to an existing segment](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/import-keys.md) to import customer keys into a segment.

| [Previous Copy and overwrite feature flag definitions between environments](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/copy-flag-definition.md) | [Next Import thousands of customer keys to an existing segment](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/import-keys.md) |

Last updated 1 month ago

Was this helpful?
```
from splitapiclient.main import get_client

#############################################
workspaceName="Default"
environmentName="Production"
trafficTypeName="employees"
customerKey="dave"
#############################################

client = get_client({'apikey': 'ADMIN API KEY'})
ws = client.workspaces.find(workspaceName)
tp = client.traffic_types.find('user', ws.id)
env = client.environments.find(environmentName, ws.id)

at1 = tp.add_attribute({"id": "attrib90", "displayName": "Age", "description": "age",
"dataType": "STRING", "isSearchable": False, "workspaceId": ws.id})
at2 = tp.add_attribute({"id": "attrib11", "displayName": "Country", "description": "country name",
"dataType": "STRING", "isSearchable": False, "workspaceId": ws.id})