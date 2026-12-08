---
title: "auth"
path: /sast-and-sca/cli/reference/auth.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
## UsageDirect link to heading(usage)

To run: `sl auth [command options]`

### Command optionsDirect link to heading(command-options)

For easy reuse in future analyses, you can store some command-related information as environment variables \(we've provided the specific environment variable below\). Note that the values for options set via environment variables override those set in a configuration file \(which, in turn, are overridden by those specified via command-line flags\).

**Option**

**Environment variable**

**Description**

`--token <token>`

`SHIFTLEFT_ACCESS_TOKEN=<token>`

The access token associated with the Qwiet account. You can obtain your access token in the [Dashboard](https://app.shiftleft.io/user/profile)

`--diagnostic`

`SHIFTLEFT_DIAGNOSTIC=true`

Allows applications to send diagnostic data back to the Qwiet and enables logging

`--no-diagnostic`

`SHIFTLEFT_NO_DIAGNOSTIC=true`

**Default** Disables diagnostic data

| [Previous sl analyze](../../../sast-and-sca/cli/reference/analyze.md) | [Next sl check-analysis v2](../../../sast-and-sca/cli/reference/check-analysis-v2.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The `auth` command authenticates the CLI with your Qwiet account and associates your applications with your organization.