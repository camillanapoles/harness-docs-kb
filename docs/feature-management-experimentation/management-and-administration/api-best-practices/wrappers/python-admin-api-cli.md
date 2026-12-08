---
title: "python-admin-api-cli"
path: /feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api-cli.md
depth: 4
in_degree: 2
out_degree: 3
images_b64: 0
---
## OverviewDirect link to heading(overview)

With the Python Admin API command-line interface \(CLI\), you can:
- Search for projects, environments, groups, users, feature flags, and segments
- List all projects, environments, groups, users, feature flags, and segments
- Export detailed definitions to JSON and optionally convert to CSV
- Copy \(clone\) feature flags and segments
- Delete groups, segments, and feature flags

This Python tool utilizes the Python PyPi library for the FME REST Admin API.

Go to the [GitHub repository](https://github.com/Split-Community/split_support_tools/tree/main/python_admin_api_tool) for details.

## SetupDirect link to heading(setup)

To set up the tool, do the following:
1. If you do not have Python 3 installed, [install it](https://www.python.org/downloads/).
  - If you are using MacOS, the `python` command is `python3`.
  - Run the following command to create an alias for `python`:
```
echo "alias python=python3\nalias pip=pip3" >> ~/.zprofile
source ~/.zprofile
```
  - Now your `python` command on MacOS runs python3.
2. Clone this repository and access it using the following commands:
```
git clone https://github.com/Split-Community/split_support_tools.git
cd split_support_tools/python_admin_api_tool/
```
3. Create a virtual environment using the following commands
```
python -m venv venv
source venv/bin/activate
```
4. Install the requirements using the following commands:
```
pip install -r requirements.txt
```
5. Make a copy of the example environment variables file using the following command:
```
cp env_sample .env
```
6. Add your Admin API Key to the `.env` file you just created.
Harness recommends using an API key that is scoped across all environments and projects. If the environment or project has access restrictions, you may encounter an error.
In cases like these, you can manually edit or ensure the API key that you are using has proper access, and temporarily disable the approval so the tool can work.
7. Run the tool using the following commands:
```
python admin_api_tool.py
```
If you are using MacOS, run the following command:
```
python3 admin_api_tool.py
```
## Cache behaviorDirect link to heading(caching)

To reduce API calls and improve response time, the script caches feature flag definitions and segment definitions on the first run if there is no cache data. Other data will be cached on the first use.

If you make changes to your feature flags or segment definitions, Harness recommends updating the cache using the Update Cache option.

## UsageDirect link to heading(usage)

The menu is straightforward with the options. There are 5 choices:
### SearchDirect link to heading(search)

The following options are available for search:

### ListDirect link to heading(list)

The following options are available for list:

The List option does not show the full details \(such as feature flag definitions or segment keys\). To get the comprehensive data, use the Export option.

### ExportDirect link to heading(export)

The following options are available for export:

By default, all exports are in JSON format. Go to the section for details.

### OperationsDirect link to heading(operations)

The following options are available for operations:

### Update cacheDirect link to heading(update-cache)

Harness recommends running this option after you have made changes to your feature flags or segments to ensure FME receives the most recent data.

## DEBUG loggingDirect link to heading(debug-logging)

If you run into issues, you can run the script with debug logging enabled for better troubleshooting:

## JSON to CSV converterDirect link to heading(json-to-csv-converter)

You can use the provided `convert_json_csv.py` to convert your JSON files to CSV files.

In the same directory of your JSON files, run the following command:

## Next stepsDirect link to heading(next-steps)
- Go to [Python PyPi library for the Admin API](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md) to use the Python library that the command-line interface is built on.
- Go to [Examples](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples.md) to review Admin API examples for common tasks.

| [Previous Wrappers](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers.md) | [Next Python Library for Admin API](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md) |

Last updated 1 month ago

Was this helpful?
```
1. Search Workspaces Or Groups
  - This searches for the name of the projects (formerly called workspaces) or the groups in your account.
2. Search Environments
  - This searches for all the environments of the same name across all projects.
3. Search Users
  - Requires the email of the users being searched. This shows information of the user and which group they are in.
4. Search Feature Flags
  - This searches for all feature flags of the same name across all projects and environments.
  - When a feature flag is found, the user can choose to export the following:
   * This feature flag's definition from a specific environment to json
   * The treatment keys to csv
   * The list of the targeting rules csv

5. Search Segments
  - This will search for all segments of the same name across all projects and environments, and will also display all the keys of the segments.
  - When a segment is found, the user can choose to export the following:
   * The segment keys to csv
```
```
1. List all workspaces
  - List all projects (formerly called workspaces) in the account.
2. List all environments
  - List all environments across all projects.
3. List all groups
  - List all the groups and the list of users.
4. List all segments
  - List all the segments and keys of each for all environments and projects.
5. List all feature Flags
  - List all the feature flags across all projects, does not show feature flag definitions (use the export option for the definitions).
6. List all users
  - List all users and their statuses.
```
```
1. Export environments
  - This exports all environments across all projects.
2. Export groups
  - This exports all groups and the users in each group.
3. Export segments definitions
  - This exports all segments definitions across all projects and environments.
4. Export segments keys
  - This lets the user choose the project, environment, the segment, and export all the keys.
5. Export feature flag definitions
  - This exports all feature flag definitions across all projects and environments.
6. Export feature flags
  - This exports all feature flags (not the definitions) across all projects and environments.
7. Export users
  - This exports all the users and their statuses, as well as group memberships.
8. Export workspaces
  - This exports all projects (formerly called workspaces) in your account.
```
```
1. Copy segment definitions
  - This allows for copying the keys of one segment to another segment. Users can choose from available lists of projects, environments, and segments to copy.
2. Copy feature flag definitions
  - This allows for copying the definitions of one feature flag to another feature flag. Users can choose from available lists of projects, environments, and feature flags to copy.
3. Delete groups
  - This forcefully deletes the group in the project you specified, regardless of the definitions. Note that this is not reversible!
4. Delete segments
  - This forcefully deletes the segment in the project you specified, regardless of the definitions. Note that this is not reversible!
5. Delete feature flags
  - This forcefully deletes the feature flag in the project you specified, regardless of the definitions. Note that this is not reversible!
```
```bash
python admin_api_tool.py --debug
```
```
python convert_json_csv.py
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.