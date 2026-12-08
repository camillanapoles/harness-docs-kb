---
title: "plsql"
path: /sast-and-sca/prezero/static-analysis-sast/analyzing-applications/plsql.md
depth: 4
in_degree: 4
out_degree: 2
images_b64: 0
---
## RequirementsDirect link to heading(requirements)

See for more information.

## Analyzing your PL/SQL codeDirect link to heading(analyzing-your-plsql-code)

To analyze your PL/SQL code, run:

```bash
sl analyze --app <name> --plsql [<path>]
```
Parameter

Description

`--app <name>`

The name of the project/module to be analyzed \(maximum length: 100 characters\)

`--plsql`

The flag identifying the code as PLSQL

`<path>`

The path to the code to be analyzed

See the [CLI reference](../../../../sast-and-sca/cli/reference/analyze.md) for additional `sl analyze` options.

## Additional parametersDirect link to heading(additional-parameters)

The analysis accepts additional parameters after a double hyphen `--`.

For example, the following ignores files listed in the referenced ignore list:

```bash
sl analyze --app <name> --plsql . -- --ignore-list ignorelist.txt
```
Where `ignorelist.txt` contains one file path per line. For example:

`--ignore-list <path>`

Path to file containing a list of files to ignore, one path per line

`--threads <num>`

Sets the number of threads used for the analysis. Set to 0 to disable multi-threading processing. Default is 1

## Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name)

To include the branch name in your Qwiet AI by Harness results, allowing you to distinguish one set of results from another, add the following to your invocation of Qwiet:

If you're working in a GitHub environment \(e.g., [GitHub Actions](https://github.com/features/actions)\), you can also use `--tag branch=${{ github.head_ref }}` to populate your branch name.

If you don't provide a branch name, but Qwiet detects one available in your environment, it will use that name.

| [Previous PHP \(Beta\)](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/php.md) | [Next Python](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/python.md) |

Last updated 2 months ago

Was this helpful?
```
./contribu/tools/Test1.sql
./contribu/tools/Test2.sql
```
```
sl analyze --tag branch=`git symbolic-ref --short HEAD`
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to analyze your PL/SQL code using Qwiet AI by Harness.