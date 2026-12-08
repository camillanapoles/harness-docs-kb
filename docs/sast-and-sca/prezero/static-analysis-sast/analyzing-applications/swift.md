---
title: "SwiftPM project"
path: /sast-and-sca/prezero/static-analysis-sast/analyzing-applications/swift.md
depth: 4
in_degree: 5
out_degree: 5
images_b64: 0
---
# SwiftPM project
sl analyze --app <name> --swiftsrc <path> -- --swift-build
```
```bash
# Xcode/make or other non-SwiftPM projects (using a captured build log)
sl analyze --app <name> --swiftsrc <path> -- --build-log-path <path>
```
```bash
sl analyze --app shiftleft-swift-example --swiftsrc .
```
```bash
sl analyze --app shiftleft-swift-example --swiftsrc --tag branch=`git symbolic-ref --short HEAD` .
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to analyze applications written in Swift using Qwiet AI by Harness. It assumes that you have already [set up and authenticated](../../../../sast-and-sca/getting-started/quickstart/setup.md) with Qwiet.

## RequirementsDirect link to heading(requirements)

See for more information.

## Analyzing your Swift applicationDirect link to heading(analyzing-your-swift-application)

To analyze your Swift application, run:

Parameter

Description

`--app <name>`

The name of the application to be analyzed \(maximum length: 100 characters\)

`--swiftsrc`

The flag identifying the application's language

`<path>`

The path to your project

See the [CLI reference](../../../../sast-and-sca/cli/reference/analyze.md) for additional `sl analyze` options.

### Additional parametersDirect link to heading(additional-parameters)

The analysis accepts additional parameters after a double hyphen `--`.

```bash
sl analyze --app <name> --swiftsrc <path> -- ...
```
To exclude specific files or directories from the analysis:

```bash
sl analyze --app <name> --swiftsrc <path> -- --exclude <path>
```
To exclude files or directories based on a regular expression match:

### Swift compiler supportDirect link to heading(swift-compiler-support)

Type information extraction via the Swift compiler is enabled by passing the `--swift-build` flag in the `sl analyze` command. When set, the tool attempts to compile the target as a Swift Package Manager \(SwiftPM\) package using `swift build`.

For projects that are not built with SwiftPM \(for example, Xcode- or make-based builds\), provide a build log that includes all swiftc invocations using the `--build-log-path <path>` option. Generate this log by capturing the output of your normal build process.

For macOS and iOS applications, make sure to run the `sl analyze` command on a host that can successfully compile the project \(for example, a macOS machine with the appropriate SDKs and toolchains installed\).

Swift 6.1 or later is required for this functionality.

### Sample usageDirect link to heading(sample-usage)

## Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name)

To include the branch name in your Qwiet AI by Harness results, allowing you to distinguish one set of results from another, add the following to your invocation of Qwiet:

If you're working in a GitHub environment \(e.g., [GitHub Actions](https://github.com/features/actions)\), you can also use `--tag branch=${{ github.head_ref }}` to populate your branch name.

If you don't provide a branch name, but Qwiet detects one available in your environment, it will use that name.

## TroubleshootingDirect link to heading(troubleshooting)

If you have any issues scanning your project, please see our [general troubleshooting page](../../../../sast-and-sca/prezero/tutorials/troubleshooting.md).

| [Previous Scala](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/scala.md) | [Next Terraform](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/terraform.md) |

Last updated 2 months ago

Was this helpful?
```bash
sl analyze --app <name> --swiftsrc <path> -- --exclude-regex <expression>
```
```