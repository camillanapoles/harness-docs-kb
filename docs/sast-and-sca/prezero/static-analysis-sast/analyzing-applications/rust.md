---
title: "rust"
path: /sast-and-sca/prezero/static-analysis-sast/analyzing-applications/rust.md
depth: 4
in_degree: 2
out_degree: 6
images_b64: 0
---
## RequirementsDirect link to heading(requirements)

See for more information.

## Analyzing your Rust applicationDirect link to heading(analyzing-your-rust-application)

To analyze your Rust application, run:

Parameter

Description

`--app <name>`

The name of the application to be analyzed \(maximum length: 100 characters\)

`--rust`

The flag identifying the application's language

`<path>`

The path to your project

See the [CLI reference](../../../../sast-and-sca/cli/reference/analyze.md) for additional `sl analyze` options.

### Additional parametersDirect link to heading(additional-parameters)

The analysis accepts additional parameters after a double hyphen `--`.

```bash
sl analyze --app <name> --rust <path> -- ...
```
To exclude specific files or directories from the analysis:

```bash
sl analyze --app <name> --rust <path> -- --exclude <path>
```
To exclude files or directories based on a regular expression match:

Additional parameter

`--exclude`

Exclude files or folders during CPG generation \(paths relative to the project directory or absolute paths\). Can be specified multiple times.

`--exclude-regex`

Exclude files or folders whose paths match the given regular expression \(matched against paths relative to the project directory\)

`--no-sysroot`

Skip sysroot loading. Faster, but standard library symbols are not resolved

`--no-resolve-cfg`

Do not resolve `#[cfg(...)]` attributes. Conditional compilation is not evaluated, so both enabled and disabled code paths may appear in the analysis

### Rust toolchain supportDirect link to heading(rust-toolchain-support)

The Rust analyzer requires both `rustc` and `cargo` to be installed and available on your `PATH`. Run `sl check-environment --rust` to verify your setup.

By default, the analyzer loads the Rust sysroot to resolve standard library symbols and evaluates `#[cfg(...)]` attributes \(for example, feature flags\). Use `--no-sysroot` or `--no-resolve-cfg` after the double hyphen when you need faster analysis and can accept reduced type information.

### Scanning for open-source vulnerabilitiesDirect link to heading(scanning-for-open-source-vulnerabilities)

For [SCA](../../../../sast-and-sca/prezero/oss-vulnerabilities.md), Qwiet looks for `Cargo.toml` and `Cargo.lock` in the project path you provided when running `sl analyze`. If your project has a `Cargo.toml` but no `Cargo.lock`, Qwiet may attempt to generate a lockfile using `cargo generate-lockfile` so transitive dependencies can be included in the scan.

Depending on how your project repo is structured, you may also need to provide an additional configuration option so that Qwiet AI by Harness can identify where your dependencies are located \(for example, if you're running `sl analyze` for a package other than `.`, use `--oss-project-dir <project-dir>` to specify the location of the directory where `Cargo.toml` or `Cargo.lock` is located\).

### Sample usageDirect link to heading(sample-usage)

## Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name)

To include the branch name in your Qwiet AI by Harness results, allowing you to distinguish one set of results from another, add the following to your invocation of Qwiet:

If you're working in a GitHub environment \(e.g., GitHub Actions\), you can also use `--tag branch=${{ github.head_ref }}` to populate your branch name.

If you don't provide a branch name, but Qwiet detects one available in your environment, it will use that name.

## TroubleshootingDirect link to heading(troubleshooting)

If you have any issues scanning your project, please see our [general troubleshooting page](../../../../sast-and-sca/prezero/tutorials/troubleshooting.md).

| [Previous Ruby \(Beta\)](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/ruby.md) | [Next Scala](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/scala.md) |

Last updated 2 months ago

Was this helpful?
```bash
sl analyze --app <name> --rust <path> -- --exclude-regex <expression>
```
```bash
sl analyze --app shiftleft-rust-example --rust .
```
```bash
sl analyze --app shiftleft-rust-example --rust --tag branch=`git symbolic-ref --short HEAD` .
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to analyze applications written in Rust using Qwiet AI by Harness. It assumes that you have already [set up and authenticated](../../../../sast-and-sca/getting-started/quickstart/setup.md) with Qwiet.