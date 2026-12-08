---
title: "export-treatments"
path: /feature-management-experimentation/management-and-administration/api-best-practices/examples/export-treatments.md
depth: 4
in_degree: 6
out_degree: 4
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this script to export feature flag names and treatments to a YAML file. You can use this YAML file with test automation tools to test all possible treatments for each feature flag.

## PrerequisitesDirect link to heading(prerequisites)
- Install the [Python Admin API Wrapper](../../../../feature-management-experimentation/management-and-administration/api-best-practices/wrappers/python-admin-api.md).
- You have created an Admin API key from the Harness FME UI.

## ConfigurationDirect link to heading(configuration)

Before running the script, update the following variables in the code:
- `ADMIN API KEY`: Your Admin API key.
- `featureFlagNames`: The names of the feature flags you want to export.
- `projectName`: The name of the project.
- `environmentName`: The name of the environment.
- `targetYamlFile`: The name of the YAML file you want the data exported into.

Run this script using Python 3 from your local machine or preferred development environment.

```python
from splitapiclient.main import get_client
from yaml import dump

#############################################
featureFlagNames=["clients", "sample_feature"]
projectName="Default"
environmentName="Production"
targetYamlFile="feature_flags_treatment"
#############################################

client = get_client({'apikey': 'ADMIN API KEY'})
ws = client.workspaces.find(projectName)
env = client.environments.find(environmentName, ws.id)

pyarr=[[]]
arrCnt=1
for featureFlagName in featureFlagNames:
  featureFlagInfo = client.split_definitions.find(featureFlagName, env.id, ws.id)
  allTreatments=featureFlagInfo._treatments
  treatmentCnt=1
  for treatment in allTreatments:
    if treatmentCnt>arrCnt:
      pyarr.append([])
      arrCnt=arrCnt+1
    if treatment._configurations != "":
      config = treatment._configurations
      pyarr[treatmentCnt-1].append({featureFlagName: {"treatment": treatment._name, "config": config}})
    else:
      pyarr[treatmentCnt-1].append({featureFlagName: {"treatment": treatment._name}})
    treatmentCnt=treatmentCnt+1
cnt=1
for curarr in pyarr:
  stream = open("temp.yaml", 'w')
  print(dump(curarr))
  stream.write(dump(curarr))
  stream.close()
  fin = open("temp.yaml")
  fout = open(targetYamlFile+str(cnt)+".yaml", 'w')
  for line in fin:
    line = line.replace("!!python/str", "")
    fout.write(line)
  fin.close()
  fout.close()
  cnt=cnt+1
```
This script accepts a list of feature flag names, fetches all treatments for each flag, and writes them to one or more YAML files.
- The first YAML file named `feature_flag_treatments_1.yaml` contains the first treatment for each feature flag.
- Each subsequent treatment is written to a separate file \(e.g. `feature_flag_treatments_2.yaml`, `feature_flag_treatments_3.yaml`\), following the same order of flags.

For example:

For `feature_flag_treatments_1.yaml`:

For `feature_flag_treatments_2.yaml`:

For `feature_flag_treatments_3.yaml`:

Each file helps you track the progression of treatments across your feature flags and can be used for version control, audits, or migration purposes.

## Next stepsDirect link to heading(next-steps)
- Go to [Export all feature flag definition JSON structures](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/export-flag-definitions.md) to export flag definition JSON structures.
- Go to [Copy feature flag definitions between projects](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/copy-flags.md) to copy flag definitions between projects.

| [Previous Get a list of feature flags with rollout status](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/get-list.md) | [Next Copy feature flag definitions between projects](../../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/copy-flags.md) |

Last updated 1 month ago

Was this helpful?
```
- feature_flag1:
  treatment: 'on'
  config: '{"name":"Staging config with spaces","value":"99"}'
- feature_flag2:
  treatment: 'on'
- feature_flag3:
  treatment: 'on'
```
```
- feature_flag1:
  treatment: 'off'
- feature_flag2:
  treatment: 'off'
- feature_flag3:
  treatment: 'off'
```
```
- feature_flag1:
  treatment: 'unallocated'
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.