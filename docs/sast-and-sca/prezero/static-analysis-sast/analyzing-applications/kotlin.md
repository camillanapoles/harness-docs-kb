---
title: "kotlin"
path: /sast-and-sca/prezero/static-analysis-sast/analyzing-applications/kotlin.md
depth: 4
in_degree: 6
out_degree: 3
images_b64: 0
---
## RequirementsDirect link to heading(requirements)

See for more information.

In addition to the prerequisites, the Kotlin analyzer requires that the dependencies of the project to be scanned are available in a folder. For the task of gathering these dependencies, we provide a Gradle plugin.

Using the Gradle plugin consists of two steps:
1. Setup of the plugin
2. Execution of the Gradle task defined by the plugin

The setup of the plugin is the same as it is for any other Gradle plugin. Gradle's [official documentation](https://docs.gradle.org/current/userguide/plugins.md) provides more information. Moreover, example code can be found on [the plugin's GitHub page](https://github.com/ShiftLeftSecurity/gather-dependencies-gradle-plugin).

The execution of the Gradle task defined by the plugin \(`gatherDependencies`\) is also standard. Run `./gradlew gatherDependencies` and dependencies will be placed into a folder like `$PROJECT_ROOT/build/gatheredDependencies`.

## Analyzing your Kotlin applicationDirect link to heading(analyzing-your-kotlin-application)

To analyze your Kotlin application, run:

```bash
sl analyze --app <name> --kotlin <path> -- --classpath 'build/gatheredDependencies'
```
Parameter

Description

`--app <name>`

The name of the application to be analyzed \(maximum length: 100 characters\)

`--kotlin`

The flag identifying the application's language

`<path>`

The location of the application's parent source directory

See the [CLI reference](../../../../sast-and-sca/cli/reference/analyze.md) for additional `sl analyze` options.

### Additional parametersDirect link to heading(additional-parameters)

The analysis accepts additional parameters after a double hyphen `--`.

`--classpath <path>`

The flag that adds a path to the folder where your dependency jars are \(e.g., if your dependency jars are in `/tmp jars`, you could provide this to `sl analyze` using `--classpath /tmp/jars`\). Can be used more than once.

`--download-dependencies`

The flag that triggers a download of the project's dependencies using Gradle or Maven

`--gradle-configuration-name <name>`

The Gradle configuration name to be used when downloading dependencies. \(defaults to `releaseCompileClasspath` if none provided\)

`--gradle-project-name <name>`

The Gradle project name to be used when downloading dependencies. \(defaults to `app` if none provided\)

`--ignore-path <path>`

The flag that adds a path to the list of directories which will be ignored during analyses. Can be used more than once.

> If you would like to use Qwiet AI by Harness to scan non-Android applications written in Kotlin \(i.e., backend services\) **or** applications written in both Java and Kotlin, please contact Qwiet's customer support team for further assistance.

## Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name)

To include the branch name in your Qwiet AI by Harness results, allowing you to distinguish one set of results from another, add the following to your invocation of Qwiet:

If you're working in a GitHub environment \(e.g., [GitHub Actions](https://github.com/features/actions)\), you can also use `--tag branch=${{ github.head_ref }}` to populate your branch name.

If you don't provide a branch name, but Qwiet detects one available in your environment, it will use that name.

| [Previous JavaScript/TypeScript](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/javascript.md) | [Next PHP \(Beta\)](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/php.md) |

Last updated 2 months ago

Was this helpful?
```bash
sl analyze --app <name> --kotlin [<path>] -- --download-dependencies --ignore-path <path>
```
```
sl analyze --tag branch=`git symbolic-ref --short HEAD`
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to analyze your applications written in Kotlin using Qwiet AI by Harness. It assumes that you have already [set up and authenticated](../../../../sast-and-sca/getting-started/quickstart/setup.md) with Qwiet.