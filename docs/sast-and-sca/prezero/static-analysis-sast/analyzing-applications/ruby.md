---
title: "ruby"
path: /sast-and-sca/prezero/static-analysis-sast/analyzing-applications/ruby.md
depth: 4
in_degree: 5
out_degree: 6
images_b64: 0
---
## RequirementsDirect link to heading(requirements)

See for more information.

## Analyzing your Ruby applicationDirect link to heading(analyzing-your-ruby-application)

Qwiet offers a [sample application](https://github.com/ShiftLeftSecurity/shiftleft-ruby-demo) that you can use to run and test Qwiet AI by Harness. It also includes a functioning configuration file to demonstrate how you can leverage GitHub Actions to automate code analysis whenever you open a new Pull Request \(PR\).

To analyze your Ruby application, run:

```bash
sl analyze --app <name> --ruby <path>
```
Parameter

Description

`--app <name>`

The name of the application to be analyzed \(maximum length: 100 characters\)

`--ruby`

The flag identifying the application's language

`<path>`

The path to your project. If you're executing `sl analyze` in the package's directory, you can pass in shorthands like `.`. You can also use `/<absolute-path-of-directory-of-package>` or `./...` \(current project and sub-projects\).

See the [CLI reference](../../../../sast-and-sca/cli/reference/analyze.md) for additional `sl analyze` options.

### Scanning for open-source vulnerabilitiesDirect link to heading(scanning-for-open-source-vulnerabilities)

For [SCA](../../../../sast-and-sca/prezero/oss-vulnerabilities.md), Qwiet looks for information about open-source packages in the project path you provided when running `sl analyze`. Depending on how your project repo is structured, you may also need to provide an additional configuration option so that Qwiet AI by Harness can identify where your dependencies are located \(for example, if you're running `sl analyze` for a package other than `.`, please use `--oss-project-dir <project-dir>` to specify the location of the `<project-dir>` directory where `Gemfile` or `Gemfile.lock` is located\).

### Sample usageDirect link to heading(sample-usage)

```bash
sl analyze --app shiftleft-ruby-demo --ruby .
```
### Additional parametersDirect link to heading(additional-parameters)

The analysis accepts additional parameters after a double hyphen `--`.

Additional parameter

`--exclude`

Exclude packages by exact match on full package path

`--exclude-regex`

Exclude packages with paths matching the given regular expression

Such parameters, if valid, are passed directly to the Ruby analyzer.

### Sample usage of additional parametersDirect link to heading(sample-usage-of-additional-parameters)

To ignore a specific file like `lib/encryption.rb` from the analysis:

## Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name)

To include the branch name in your Qwiet AI by Harness results, allowing you to distinguish one set of results from another, add the following to your invocation of Qwiet:

If you're working in a GitHub environment \(e.g., [GitHub Actions](https://github.com/features/actions)\), you can also use `--tag branch=${{ github.head_ref }}` to populate your branch name.

If you don't provide a branch name, but Qwiet detects one available in your environment, it will use that name.

## TroubleshootingDirect link to heading(troubleshooting)

If you have any issues scanning your project, please see our [general troubleshooting page](../../../../sast-and-sca/prezero/tutorials/troubleshooting.md).

| [Previous Python](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/python.md) | [Next Rust \(Beta\)](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/rust.md) |

Last updated 2 months ago

Was this helpful?
```bash
sl analyze --app <name> --ruby [<path>] -- --exclude 'lib/encryption.rb'
```
```bash
sl analyze --tag branch=$(git symbolic-ref --short HEAD)
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to analyze your applications written in Ruby using Qwiet AI by Harness. It assumes that you have already [set up and authenticated](../../../../sast-and-sca/getting-started/quickstart/setup.md) with Qwiet.