---
title: "modify-findings-python"
path: /sast-and-sca/prezero/tutorials/modify-findings-python.md
depth: 3
in_degree: 4
out_degree: 4
images_b64: 0
---
## PrerequisitesDirect link to heading(prerequisites)

We assume that you have a GitHub repo that you're [scanning using Qwiet AI by Harness](../../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/github.md).

## Step 1: Create the configuration fileDirect link to heading(step-1-create-the-configuration-file)

In the root directory, create a [configuration file](../../../sast-and-sca/prezero/customization/config-file.md) called **ngsast.yaml** that includes the following:

```
ngsast:
- app:
  name: shiftleft-python-example
  modify-findings:
   - downgrade_sqli

finding-modifications:
 downgrade_sqli:
  # Use filter to specify the category
  filter:
   category:
    - SQL Injection
  # Specify the value for the tags, such as cvss_score or severity,
  # that you would like to use. Optionally, you can add a custom tag
  # (e.g, a tag indicating the reason a vuln is marked as such)
  tags:
   - key: cvss_score
    value: 5
   - key: cvss_31_severity_rating
    value: medium
   - key: severity
    value: moderate
   - key: reason
    value: appsec_approved
```
## Step 2: Run the actionDirect link to heading(step-2-run-the-action)

Qwiet will automatically check your config file for rules defined as `finding-modifications`. If this exists, Qwiet will modify your findings whenever you run `sl analyze` as part of your Action.

## Testing your changesDirect link to heading(testing-your-changes)

Once you've implemented these changes, all identified SQL Injection vulnerabilities will be automatically marked with a status of **medium** instead of **critical** once your workflow runs.

| [Previous Suppressing findings based on defined patterns](../../../sast-and-sca/prezero/tutorials/suppress-findings.md) | [Next Troubleshooting](../../../sast-and-sca/prezero/tutorials/troubleshooting.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article will show you how to use Qwiet's modifying findings feature to change the vulnerability's assigned severity level after initial code analysis.