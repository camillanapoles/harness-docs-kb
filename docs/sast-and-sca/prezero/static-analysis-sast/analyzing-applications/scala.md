---
title: "scala"
path: /sast-and-sca/prezero/static-analysis-sast/analyzing-applications/scala.md
depth: 4
in_degree: 5
out_degree: 6
images_b64: 0
---
## RequirementsDirect link to heading(requirements)

See for more information.

## Analyzing your Scala applicationDirect link to heading(analyzing-your-scala-application)

To analyze your Scala application, run:

```bash
sl analyze --app <name> --java [<path>]
```
Parameter

`--app <name>`

The name of the application to be analyzed \(maximum length: 100 characters\)

`--java`

The flag identifying the application's language

`<path>`

The location of the application's `.jar` / `.war` file to be analyzed

See the [CLI reference](../../../../sast-and-sca/cli/reference/analyze.md) for additional `sl analyze` options.

### SCADirect link to heading(sca)

To [identify open-source vulnerabilities](../../../../sast-and-sca/prezero/oss-vulnerabilities.md), Qwiet AI by Harness automatically searches for build manifests in the directory from which you run `sl analyze` \(while you must provide the packaged artifact or the project pacakge, Qwiet AI by Harness assumes that the directory from which you run `sl analyze` is the directory that contains the application's source code\).

Depending on how your project repo is structured, you may need to provide the following configuration options so that Qwiet AI by Harness can identify where your dependencies are located:

**Configuration option**

**Description**

`--oss-project-dir <project-path>`

The \(non-default\) location where projects are defined

`--oss-subproject <subproject-name>`

For sbt projects only: collect open-source package information **only** from a specific subproject. This flag should only be used for complex monorepos/multi-project builds

## Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name)

To include the branch name in your Qwiet AI by Harness results, allowing you to distinguish one set of results from another, add the following to your invocation of Qwiet:

If you're working in a GitHub environment \(e.g., [GitHub Actions](https://github.com/features/actions)\), you can also use `--tag branch=${{ github.head_ref }}` to populate your branch name.

If you don't provide a branch name, but Qwiet detects one available in your environment, it will use that name.

## Source code viewDirect link to heading(source-code-view)

The Qwiet Dashboard's findings list can include URLs that, when used, will [direct you](../../../../sast-and-sca/prezero/ui/application-details/settings.md) to the specific source code lines where the vulnerability occurs.

However, to leverage Qwiet's source code view with Scala applications, you **must** . Qwiet AI by Harness uses the byte code, not the source code, for analysis, so you'll need to provide additional information about your filepath structure to ensure that Qwiet AI by Harness generates the links properly.

| [Previous Rust \(Beta\)](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/rust.md) | [Next Swift \(Beta\)](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/swift.md) |

Last updated 2 months ago

Was this helpful?
```
sl analyze --tag branch=`git symbolic-ref --short HEAD`
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to analyze your applications that are written in Scala using Qwiet AI by Harness. It assumes that you have already [set up and authenticated](../../../../sast-and-sca/getting-started/quickstart/setup.md) with Qwiet.