---
title: "Ensure your application dependencies are restored"
path: /sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md
depth: 4
in_degree: 8
out_degree: 6
images_b64: 0
---
# Ensure your application dependencies are restored
sl.exe analyze --app <name> --csharp [<path>]
```
```bash
sl analyze --app <name> --csharp [<path>] -- --cpg-root-dir /repo/root/path
```
```
sl.exe analyze --tag branch=`git symbolic-ref --short HEAD`
```
```bash
sl.exe analyze --csharp --verbose --app Xyz app.csproj
```
```
# for *nix systems
export DOTNET_GCHeapHardLimitPercent=80 # 80% _OR_
export DOTNET_GCHeapHardLimit=34359738368 # 32GB

# for Windows systems
set DOTNET_GCHeapHardLimitPercent=80 # 80% _OR_
set DOTNET_GCHeapHardLimit=34359738368 # 32GB
```
```bash
# Recursively find all .sln files and scan them with Qwiet AI by Harness
# Be sure to change the app.group value from "test-appgroup" to your preferred name
Get-ChildItem -Path . -Filter *.sln -Recurse -ErrorAction SilentlyContinue -Force | ForEach-Object {
sl.exe analyze --csharp --oss-project-dir $($_.Directory) --tag app.group=test-appgroup --app $($_.Name -replace '.sln', '') $($_.FullName)
}
```
```bash
# Recursively find all .csproj files and scan them with Qwiet AI by Harness
# Use this when .sln based scans are taking too long
# Be sure to change the app.group value from "test-appgroup" to your preferred name
Get-ChildItem -Path . -Filter *.csproj -Recurse -ErrorAction SilentlyContinue -Force | ForEach-Object {
sl.exe analyze --csharp --oss-project-dir $($_.Directory) --tag app.group=test-appgroup --app $($_.Name -replace '.csproj', '') $($_.FullName)
}
```
```bash
sl.exe analyze --app yourApp --csharp <path-to-sln-or-csproj> -- --disable-razor
```
```bash
sl analyze ... -- --ignore-project /tmp/app/libA.csproj /tmp/app/libB.csproj ...
```
```bash
# ignore .csproj files in any sub-directory of tests
sl analyze ... -- --ignore-project tests/**/*.csproj
```
```bash
found via --ignore-project: <your/file/path>
```
```bash
sl.exe analyze --app yourApp --csharp <path-to-sln-or-csproj> -- --without-ProjectReference
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to analyze your applications written in C\# using Qwiet AI by Harness. It assumes that you have already [set up and authenticated](../../../../sast-and-sca/getting-started/quickstart/setup.md) with Qwiet.

## RequirementsDirect link to heading(requirements)

See for more information.

## Preparing your application for analysisDirect link to heading(preparing-your-application-for-analysis)

Before analyzing your code with Qwiet AI by Harness, we recommend:
- Restoring the dependencies of your application;
- Building your application \(since this will implicitly restore your application's dependencies *and* produce additional artifacts that may be useful for analysis\).

### .NET applicationDirect link to heading(net-application)

You can restore and build a .NET application as follows:
1. Launch a command prompt
2. Navigate to your project location
3. Restore NuGet packages by running

```
dotnet restore <MySolution.sln>
```
1. Start the build by running

```
dotnet build <MySolution.sln>
```
If you are using a .NET SDK of .NET Core 3.1 or greater, then you can skip the `dotnet restore ...`.

### .NET Framework applicationDirect link to heading(net-framework-application)

You can restore and build a .NET Framework application with the following:
1. Launch the [Developer Command Prompt for Visual Studio](https://docs.microsoft.com/en-us/dotnet/framework/tools/developer-command-prompt-for-vs)
2. Navigate to your project location
3. Restore NuGet packages by running

## Analyzing your C\ applicationDirect link to heading(analyzing-your-c-application)

Qwiet offers a [sample application](https://github.com/ShiftLeftSecurity/shiftleft-csharp-demo) that you can use to run and test Qwiet AI by Harness. It also includes a functioning configuration file to demonstrate how you can leverage Azure Pipelines or GitHub Actions to automate code analysis whenever you open a new Pull Request \(PR\).

To analyze your C\# application, run:

> Non-Windows users should invoke the Qwiet CLI using `sl` instead of `sl.exe`.

Parameter

Description

`--app <name>`

The name of the application to be analyzed \(maximum length: 100 characters\)

`--csharp2cpg-signed-binary`

\(Optional\) On macOS, use a signed self-contained analysis binary instead of using the system `dotnet` as a driver.

`--csharp`

The flag identifying the application's language

`<path>`

The location of the application's `.csproj` or .`sln` file to be analyzed

See the [CLI reference](../../../../sast-and-sca/cli/reference/analyze.md) for additional `sl.exe analyze` options.

### Additional parametersDirect link to heading(additional-parameters)

The analysis accepts additional parameters after a double hyphen `--`.

Additional parameter

`--cpg-root-dir`

Absolute or relative path to a directory from which all filepaths will be relative to. If this CLI option and parameter are not specified, then it defaults to the directory of the first input solution, project file, or .cs file. Does not expand special path characters like `~`.

`--exclude`

Absolute or relative path\(s\) to directories whose contents should be excluded from analysis. No `.sln`, `.csproj`, or `.cs` files contained in this directory or its subdirectories will be included in the generated CPG. Symbolic links are not followed. Special characters like `~` are not expanded. Path syntax should be consistent with the current OS, otherwise, the behavior is undefined. May be specified multiple times.

`--exclude-regex`

A double-quoted regex specifying the files to exclude during the analysis. The match is to the absolute file path. No `.sln`, `.csproj`, or `.cs` files contained in this directory or its subdirectories will be included in the generated CPG. Symbolic links are not followed. Syntax should be accepted by the .NET's regex library \(System.Text.RegularExpressions.Regex\), which is similar to PCRE.

`--discover-target-frameworks`

If this flag is set, then for each project that needs to be loaded with buildalyzer, `csharp2cpg` first parses the project file XML and pulls all static strings in an item. Then it sorts these target framework values according to Qwiet's preference, and then tries each TFM in order until one succeeds at loading the project. This parameter is preferred to `--target-framework`.

`--target-framework`

A single target-framework moniker \(TFM\) string, e.g., `--target-framework net6.0`. Providing a specific target framework can decrease the time it takes for csharp2cpg to build your projects if they are [multi-targeted](https://learn.microsoft.com/en-us/nuget/create-packages/multiple-target-frameworks-project-file). This string should correspond to one item from your `.csproj` files' `<TargetFramework>` property. If the provided string is not compatible with at least one of the `<TargetFramework>` property of each `.csproj` file being analyzed, then csharp2cpg may emit build errors. For a list of target framework monikers commonly used by the .NET ecosystem and csharp2cpg, see [https://learn.microsoft.com/en-us/dotnet/standard/frameworks](https://learn.microsoft.com/en-us/dotnet/standard/frameworks). Please only use this option if all the projects in the solution are targetting the same framework. Otherwise please use `--discover-target-frameworks`, if needed.

### Sample usage of additional parametersDirect link to heading(sample-usage-of-additional-parameters)

To adjust all paths that the C\# application is relative to, use the following. In this example, all paths will become `/repo/root/path/app1/example`:

### SCADirect link to heading(sca)

To [identify open-source vulnerabilities](../../../../sast-and-sca/prezero/oss-vulnerabilities.md), Qwiet AI by Harness automatically searches for build manifests in the project path you provided when running `sl.exe analyze`. However, depending on how your project repo is structured, you may need to provide `--oss-project-dir <project-path>` so that Qwiet AI by Harness can identify your dependencies.

Ensure that the application was built to include all used dependencies.

## Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name)

To include the branch name in your Qwiet AI by Harness results, allowing you to distinguish one set of results from another, add the following to your invocation of Qwiet:

If you're working in a GitHub environment \(e.g., [GitHub Actions](https://github.com/features/actions)\), you can also use `--tag branch=${{ github.head_ref }}` to populate your branch name.

If you don't provide a branch name, but Qwiet detects one available in your environment, it will use that name.

## Enabling log informationDirect link to heading(enabling-log-information)

By default, we print logs at the **Information** level. If you would like more detailed information, pass in the `--verbose` flag:

You can find the logs generated by Qwiet in the Windows temp directory.

## MemoryDirect link to heading(memory)

When running code analysis, we recommend using a heap size that includes an additional 20% to ensure sufficient physical memory on your server for other requirements.

Setting either the "heap limit percent" or "heap limit" can accomplish this, e.g. by exporting the settings as an environment variable:

Refer to the documentation about [runtime configuration options for garbage collection](https://learn.microsoft.com/en-us/dotnet/core/runtime-config/garbage-collector) for more details.

## TroubleshootingDirect link to heading(troubleshooting)

If you have any issues scanning your project, please see our [general troubleshooting page](../../../../sast-and-sca/prezero/tutorials/troubleshooting.md), as well as our C\#-specific suggestions that follow.

### Recursively finding and scanning your solution/project filesDirect link to heading(recursively-finding-and-scanning-your-solutionproject-files)

The following example shows you how to modify the `sl.exe analyze` invocation to recursively find all `.sln` files and scan them with Qwiet:

Alternatively, you can recursively find and scan all .csproj files if `.sln`-based scans are taking too long:

## Improving performance by omitting Razor files from the scanDirect link to heading(improving-performance-by-omitting-razor-files-from-the-scan)

By default, Qwiet AI by Harness looks for and scans Razor files included in your project. If you would like to disable this functionality to improve performance, you can pass in `--disable-razor` after a double hyphen:

## Excluding projects from the scanDirect link to heading(excluding-projects-from-the-scan)

Qwiet AI by Harness allows you to exclude one or more projects from your scan. This is helpful if:
- You'd like to avoid scanning test projects;
- You'd like to exclude a project to improve performance;
- A project within your application is causing your scan to fail.

To exclude projects, pass in `--ignore-project` after a double hyphen:

You can pass in either full or relative file paths, and you can use wildcards when passing in either path type:

To ensure that Qwiet AI by Harness recognized the file path provided as part of `--ignore-project`, look for the following log message:

## Deprecated flagsDirect link to heading(deprecated-flags)

The `--dotnet`, `--dotnet-core`, and `--dotnet-framework` flags have been deprecated, since Qwiet AI will automatically select the best option for the application. However, Qwiet AI is backward compatible, so including one of these flags will present no problem.

The `--msbuild-proj` and `--msbuild-proj-iter` flags have been deprecated. These were previously used to control how transitive project dependencies are included in the scan. The new behavior of Qwiet AI is to always include these transitive dependencies by including them similar to how the compiler includes them during compilation. This behavior can be avoided by specifying the `--without-ProjectReference` flag, but specifying this flag may cause Qwiet AI to miss security vulnerabilities since not all types and dependencies will be available during analysis:

| [Previous C/C\+\+](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c.md) | [Next Go](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/golang.md) |

Last updated 2 months ago

Was this helpful?
```
nuget.exe restore <MySolution.sln>
```
```
msbuild <MySolution.sln>
```
```