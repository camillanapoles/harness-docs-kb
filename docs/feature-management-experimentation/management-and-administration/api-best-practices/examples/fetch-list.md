---
title: "fetch-list"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/fetch-list.md
depth: 4
in_degree: 4
out_degree: 5
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to fetch a list of all users that were invited to the FME account.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.

Run this script using Python 3 from your local machine or preferred development environment.

```python
from splitapiclient.main import get_client

client = get_client({'apikey': 'ADMIN API KEY'})
for user in client.users.list('ACTIVE'):
  print (user._email, user._status)
for user in client.users.list('DEACTIVATED'):
  print (user._email, user._status)
for user in client.users.list('PENDING'):
  print (user._email, user._status)
```
## Next stepsDirect link to heading(next-steps)
- Go to [Managing users and groups](../../../../feature-management-experimentation/management-and-administration/api-best-practices/users-and-groups.md) to manage users and groups with the Admin API.
- Go to [Examples](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples.md) to browse more Admin API examples.

| [Previous Export all feature flags that have not received impressions from a specific date](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/export-flags.md) | [Next Copy and overwrite feature flag definitions between environments](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/copy-flag-definition.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.