---
title: "c"
path: /sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c.md
depth: 4
in_degree: 6
out_degree: 6
images_b64: 0
---
## RequirementsDirect link to heading(requirements)

See for more information.

## Analyzing your C/C\+\+ applicationDirect link to heading(analyzing-your-cc-application)

Qwiet offers a [sample application](https://github.com/ShiftLeftSecurity/shiftleft-c-demo) that you can use to run and test Qwiet AI by Harness.

To analyze your C/C\+\+ application, run:

```bash
sl analyze --app <name> --c </path/to/code>
```
Parameter

Description

`--app <name>`

The name of the application to be analyzed \(maximum length: 100 characters\)

`--c`

The flag identifying the application's language

`<path/to/code>`

The path to your project

See the [CLI reference](../../../../sast-and-sca/cli/reference/analyze.md) for additional `sl analyze` options.

### Additional parametersDirect link to heading(additional-parameters)

The analysis accepts additional parameters after a double hyphen `--`.

For example, the following enables scanning of C/C\+\+ system header files if you have GCC and g\+\+ installed for the auto-discovery of such files:

```bash
sl analyze --app <name> --c </path/to/code> -- --with-include-auto-discovery
```
`--exclude <path>`

Exclude the specified file/directory during code analysis; the path provided must either be an absolute path or a relative path to the project directory; can be specified multiple times

`--exclude-regex <value>`

A regex specifying the files to exclude during the analysis \(the match is to the absolute file path\), e.g., `--exclude-regex ".*([-.])min\.c"`

`--with-include-auto-discovery`

Enables scanning of system header files if you have GCC and g\+\+ installed for the auto-discovery of such files

`--compilation-database <path>`

Enables the processing of compilation database files \(e.g., compile\_commands.json\)

### Using a compilation databaseDirect link to heading(using-a-compilation-database)

When analyzing C/C\+\+ applications, Qwiet AI by Harness can extract compiler options, source files, and other build information from a compilation database. This allows the analysis to be more consistent with the build configuration.

To generate a compilation database for **CMake** based builds, use the `CMAKE_EXPORT_COMPILE_COMMANDS` environment variable. See the [CMake documentation](https://cmake.org/cmake/help/latest/variable/CMAKE_EXPORT_COMPILE_COMMANDS.md) for additional details. **Clang** based builds are also supported, but additional tools such as [Build EAR](https://github.com/rizsotto/Bear) or [Compilation Database Generator](https://github.com/nickdiego/compiledb) might be required. See the [Clang documentation](https://clang.llvm.org/docs/JSONCompilationDatabase.md) for additional details.

For example, take the following `Makefile`:

To generate a compilation database for a Make-based project using [compiledb](https://github.com/nickdiego/compiledb), run the following command:

The compilation database will look something like this:

Once you have a compilation database, you can provide it during the analysis invocation:

### SCADirect link to heading(sca)

To [identify open-source vulnerabilities](../../../../sast-and-sca/prezero/oss-vulnerabilities.md), Qwiet AI by Harness automatically searches for build manifests in the project path you provided when running `sl analyze`. Currently, only the [Conan](https://conan.io/) package manager is supported. Note that if you only have a `conanfile.txt`, Qwiet will only be able to list your direct dependencies. Therefore we recommend to generate a `conan.lock` file using `conan lock create`, Qwiet will also include all transitive dependencies.

### Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name)

To include the branch name in your Qwiet AI by Harness results, allowing you to distinguish one set of results from another, add the following to your invocation of Qwiet:

If you're working in a GitHub environment \(e.g., [GitHub Actions](https://github.com/features/actions)\), you can also use `--tag branch=${{ github.head_ref }}` to populate your branch name.

If you don't provide a branch name, but Qwiet detects one available in your environment, it will use that name.

## TroubleshootingDirect link to heading(troubleshooting)

If you have any issues scanning your project, please see our [general troubleshooting page](../../../../sast-and-sca/prezero/tutorials/troubleshooting.md).

| [Previous Apex](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/apex.md) | [Next C\#](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md) |

Last updated 2 months ago

Was this helpful?
```bash
all: shiftleft-c-demo

shiftleft-c-demo:
 gcc -o shiftleft-c-demo main.c
clean:
 rm shiftleft-c-demo
```
```
compiledb make
```
```
[
 {
 "directory": "/Users/gacevedo/Development/shiftleft-c-demo",
 "arguments": [
  "gcc",
  "-o",
  "shiftleft-c-demo",
  "main.c"
 ],
 "file": "main.c"
 }
]
```
```bash
sl analyze --app <name> --c </path/to/code> -- --compilation-database compile_commands.json
```
```bash
sl analyze --app <name> --c --tag branch=`git symbolic-ref --short HEAD` </path/to/code>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to analyze your applications written in C/C\+\+ using Qwiet AI by Harness. It assumes that you have already [set up and authenticated](../../../../sast-and-sca/getting-started/quickstart/setup.md) with Qwiet.