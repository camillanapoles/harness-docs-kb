---
title: "Example analysis remediation config"
path: /sast-and-sca/cli/reference/remediation.md
depth: 3
in_degree: 7
out_degree: 3
images_b64: 0
---
# Example analysis remediation config
methods:
# - method: org.slf4j.Logger.info:void(java.lang.String,java.lang.Object)
#  tags:
#   - key: category
#    value: Sensitive Data Leak
# - pattern: Logger.debug
#  tags:
#   - key: category
#    value: Sensitive Data Leak
```bash
**Testing your definitions**: run `sl remediation dry-run --config <filename>.yaml --app <yourApplication>` to preview the changes that would be made based on the rules you defined in your configuration file. This command prints to the command line the methods Qwiet has identified as matching the parameters you defined. No changes are made at this time.

> Once you have created and tested your file using `sl remediation`, you will need to provide the config file using the `--remediation-config` flag when running `sl analyze`. See the [tutorial](../../../sast-and-sca/prezero/tutorials/suppress-findings.md) for full instructions.

| [Previous sl policy](../../../sast-and-sca/cli/reference/policy.md) | [Next sl sarif export](../../../sast-and-sca/cli/reference/sarif.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The `remediation` command is used to create a config file with rules and patterns that determine which findings are suppressed when running `sl analyze`.

## UsageDirect link to heading(usage)

To run: `sl remediation [command options]`

### Command optionsDirect link to heading(command-options)

**Option**

**Description**

`config`

Create a remediation config file

`dry-run`

Test run your vulnerability remediation config. Does **not** make any changes to your findings at this time

### ExampleDirect link to heading(example)

**Creating your config file**: run `sl remediation config <filename>.yaml` to create a sample config file that you can modify:

```