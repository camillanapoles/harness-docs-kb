---
title: "count-lines"
path: /sast-and-sca/cli/reference/count-lines.md
depth: 3
in_degree: 4
out_degree: 2
images_b64: 0
---
## UsageDirect link to heading(usage)

To run: `sl count-lines [command options] <path-to-directory>`

### Command optionsDirect link to heading(command-options)

**Option**

**Description**

`--js`

Use to indicate the project is a JavaScript application

`--csharp`

Use to indicate the project is a C\# application

`--go`

Use to indicate the project is a Go application

`--java`

Use to indicate the project is a Java/Scala application

`--kotlin`

Use to indicate the project is a Kotlin application

`--php`

Use to indicate the project is a PHP application

`--python`

Use to indicate the project is a Python application

`--ruby`

Use to indicate the project is a Ruby application

## Sample usageDirect link to heading(sample-usage)

```bash
$ sl count-lines --js sample-apps/sl-angular
552 lines for 28 JavaScript files in sample-apps/sl-angular
```
| [Previous sl check-environment](../../../sast-and-sca/cli/reference/check-environment.md) | [Next sl finding status](../../../sast-and-sca/cli/reference/finding-status.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The `sl count-lines` command allows you to count the lines of code in a given directory. This information can help you determine if the workstation you're running Qwiet AI by Harness on can support code analysis.

> The command will try to exclude directories that do not contain your application code directly \(e.g., `node_modules` for Node.js or `vendor` for Go\).