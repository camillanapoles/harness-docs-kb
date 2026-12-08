---
title: "groovy"
path: /sast-and-sca/prezero/static-analysis-sast/analyzing-applications/groovy.md
depth: 4
in_degree: 3
out_degree: 3
images_b64: 0
---
## RequirementsDirect link to heading(requirements)

See for more information.

## Analyzing your Groovy codeDirect link to heading(analyzing-your-groovy-code)

To analyze your Groovy code, run:

```bash
sl analyze --app <name> --groovy [<path>]
```
Parameter

Description

`--app <name>`

The name of the project/module to be analyzed \(maximum length: 100 characters\)

`--groovy`

The flag identifying the code as Groovy

`<path>`

The path to the code to be analyzed

See the [CLI reference](../../../../sast-and-sca/cli/reference/analyze.md) for additional `sl analyze` options.

## Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name)

To include the branch name in your Qwiet AI by Harness results, allowing you to distinguish one set of results from another, add the following to your invocation of Qwiet:

```
sl analyze --tag branch=`git symbolic-ref --short HEAD`
```
If you're working in a GitHub environment \(e.g., [GitHub Actions](https://github.com/features/actions)\), you can also use `--tag branch=${{ github.head_ref }}` to populate your branch name.

If you don't provide a branch name, but Qwiet detects one available in your environment, it will use that name.

| [Previous Go](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/golang.md) | [Next Java](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/java.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Qwiet uses CodeNarc to deliver this feature. `codenarc` is licensed under the [Apache License 2.0](https://github.com/CodeNarc/CodeNarc/blob/master/LICENSE.txt)

This article shows you how to analyze your Groovy code using Qwiet AI by Harness.