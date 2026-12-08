---
title: "multilanguage"
path: /sast-and-sca/prezero/static-analysis-sast/analyzing-applications/multilanguage.md
depth: 4
in_degree: 4
out_degree: 17
images_b64: 0
---
## RequirementsDirect link to heading(requirements)

See for more information.

## Analyzing a multilanguage applicationDirect link to heading(analyzing-a-multilanguage-application)

Qwiet offers a [sample application](https://github.com/ShiftLeftSecurity/shiftleft-java-demo) that you can use to run and test Qwiet AI by Harness.

To analyze your multilanguage application, run:

```bash
sl analyze --app <name> </path/to/code>
```
Parameter

Description

`--app <name>`

The name of the application to be analyzed \(maximum length: 100 characters\)

`<path/to/code>`

The path to your project

See the [CLI reference](../../../../sast-and-sca/cli/reference/analyze.md) for additional `sl analyze` options.

## Additional parametersDirect link to heading(additional-parameters)

Parameters after a double hyphen `--` are applied to all languages. To specify additional parameters for individial languages, use `--<language>.<option>=<value>` after the double hyphen `--`.

For example:

```bash
sl analyze --app my_app . -- --c.exclude-regex=".*([-.])min\.c"
```
This is the equivalent to:

For information about language-specific features, please [review the options available as part of `sl analyze`](../../../../sast-and-sca/cli/reference/analyze.md) or the page appropriate for your application:
<details>
<summary>Menu</summary>

- [Apex](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/apex.md)
- [C/C\+\+](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c.md)
- [C\#](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md)
- [Go](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/golang.md)
- [Java](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/java.md)
- [JavaScript/Typescript](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/javascript.md)
- [Kotlin](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/kotlin.md)
- [PHP](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/php.md)
- [PL/SQL](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/plsql.md)
- [Python](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/python.md)
- [Ruby](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/ruby.md)
- [Scala](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/scala.md)
- [Swift](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/swift.md)
- [Terraform](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/terraform.md)

</details>


## Excluding languagesDirect link to heading(excluding-languages)

One or more languages can be exclude from the analysis using the option `--exclude-languages <language>` one or more times. For example:

## Disable multilanguageDirect link to heading(disable-multilanguage)

Multilanguage can be disabled for a particular analysis using the option `--disable-multilanguage-analysis`. The most prevalent language will be detected and used for analysis \(unless a language option is specified\). For example:

## Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name)

To include the branch name in your Qwiet AI by Harness results, allowing you to distinguish one set of results from another, add the following to your invocation of Qwiet:

If you're working in a GitHub environment \(e.g., [GitHub Actions](https://github.com/features/actions)\), you can also use `--tag branch=${{ github.head_ref }}` to populate your branch name.

If you don't provide a branch name, but Qwiet detects one available in your environment, it will use that name.

## TroubleshootingDirect link to heading(troubleshooting)

If you have any issues scanning your project, please see our [general troubleshooting page](../../../../sast-and-sca/prezero/tutorials/troubleshooting.md).

| [Previous Terraform](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/terraform.md) | [Next Workflow integrations](../../../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations.md) |

Last updated 2 months ago

Was this helpful?
```bash
sl analyze --app my_c_app -c . -- --exclude-regex ".*([-.])min\.c"
```
```bash
sl analyze --app my_app --exclude-languages jssrc --exclude-languages pythonsrc .
```
```bash
sl analyze --disable-multilanguage-analysis --app my_app .
```
```bash
sl analyze --app <name> --tag branch=`git symbolic-ref --short HEAD` </path/to/code>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to analyze your applications written in multiple languages using Qwiet AI by Harness. It assumes that you have already [set up and authenticated](../../../../sast-and-sca/getting-started/quickstart/setup.md) with Qwiet.