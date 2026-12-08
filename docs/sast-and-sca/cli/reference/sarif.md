---
title: "sarif"
path: /sast-and-sca/cli/reference/sarif.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
## UsageDirect link to heading(usage)

To run: `sl sarif export [command options]`

### Command optionsDirect link to heading(command-options)

For easy reuse in future analyses, you can store some command-related information as environment variables \(we've provided the specific environment variable below\). Note that the values for options set via environment variables override those set in a configuration file \(which, in turn, are overridden by those specified via command-line flags\).

**Option**

**Environment variable**

**Description**

`--report-file <path>`

Path to store the generated SARIF report \(default: `output.sarif`\)

`--scan <ID>`

The scan ID to use for fetching findings

`--app <name>` or `-a <name>`

`SHIFTLEFT_APP=<name>`

The name of the application the analysis is for

| [Previous sl remediation](../../../sast-and-sca/cli/reference/remediation.md) | [Next sl scm-secrets](../../../sast-and-sca/cli/reference/scm-secrets.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The `sarif export` command allows you to export Qwiet findings in the Static Analysis Results Interchange Format \(SARIF\). This feature is primarily designed to export findings to import into GitHub Code Scanning.