---
title: "ngsast"
path: /sast-and-sca/cli/reference/ngsast.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
## UsageDirect link to heading(usage)

To run: `sl ngsast [command options]`

### Command optionsDirect link to heading(command-options)

**Option**

**Arguments**

**Description**

`default`

Create a default \(sample\) config file for Qwiet AI by Harness

`validate`

Validate a custom config file for Qwiet AI by Harness; does **not** run code analysis. If the config file isn't located in the default location \(i.e., the root of the project repo\), provide the path using the `--config` flag: `sl ngsast validate --config path/to/config/file.yaml`

| [Previous sl finding status](../../../sast-and-sca/cli/reference/finding-status.md) | [Next sl policy](../../../sast-and-sca/cli/reference/policy.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The `ngsast` command allows you to generate a sample Qwiet AI by Harness configuration file and validate any changes you make.