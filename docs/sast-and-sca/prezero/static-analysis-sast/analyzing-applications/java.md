---
title: "java"
path: /sast-and-sca/prezero/static-analysis-sast/analyzing-applications/java.md
depth: 4
in_degree: 7
out_degree: 7
images_b64: 0
---
## RequirementsDirect link to heading(requirements)

See for more information.

## Analyzing your Java applicationDirect link to heading(analyzing-your-java-application)

To analyze your Java application's source files, run:

```bash
sl analyze --app <name> --javasrc [<path-to-sourcecode>]
```
Parameter

Description

`--app <name>`

The name of the application to be analyzed \(maximum length: 100 characters\)

`--javasrc`

The flag identifying the application's language

`<path>`

The location of the application's code to be analyzed

## Additional parametersDirect link to heading(additional-parameters)

The analysis accepts additional parameters after a double hyphen `--`.

For example, the following excludes any folder with `tests` in its path:

```bash
sl analyze --app Xyz --javasrc /path/to/my/java-project -- --exclude-regex 'tests'
```
Such parameters, if valid, are passed directly to the Java plugin.

`--exclude <path>`

Exclude the specified file/directory during code analysis; the path provided must either be an absolute path or a relative path to the project directory; can be specified multiple times

`--exclude-regex <value>`

a regex specifying files to exclude during CPG generation \(paths relative to `<input-dir>` are matched\)

`--enable-early-schema-checking`

enables early schema validation during AST creation \(disabled by default\)

`--enable-file-content`

add the raw source code to the content field of FILE nodes to allow for method source retrieval via offset fields \(disabled by default\)

`--inference-jar-paths <value>`

extra jars used only for type information \(comma-separated list of paths\)

`--delombok-java-home <value>`

Optional override to set java home used to run Delombok. Java 17 is recommended for the best results.

`--delombok-mode <value>`

Specifies how delombok should be executed. Options are

`no-delombok` → do not use delombok for analysis or type information.

`default` → run delombok if a lombok dependency is found and analyse delomboked code.

`types-only` → run delombok, but use it for type information only

`run-delombok` → run delombok and use delomboked source for both analysis and type information.

`--jdk-path <value>`

JDK used for resolving builtin Java types. If not set, current classpath will be used

## Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name)

To include the branch name in your Qwiet AI by Harness results, allowing you to distinguish one set of results from another, add the following to your invocation of Qwiet:

If you're working in a GitHub environment \(e.g., [GitHub Actions](https://github.com/features/actions)\), you can also use `--tag branch=${{ github.head_ref }}` to populate your branch name.

If you don't provide a branch name, but Qwiet detects one available in your environment, it will use that name.

## MemoryDirect link to heading(memory)

When running code analysis, we recommend using a heap size that includes an additional 20% to ensure sufficient physical memory on your server for other requirements \(e.g., Java\).

We recommend setting a process environment variable called `SHIFTLEFT_JAVA_OPTS` \(e.g., `SHIFTLEFT_JAVA_OPTS="-Xmx10g"`\) that allows for the running of Qwiet to set the heap memory required for your particular application.

## TroubleshootingDirect link to heading(troubleshooting)

If you have any issues scanning your project, please see our [general troubleshooting page](../../../../sast-and-sca/prezero/tutorials/troubleshooting.md), as well as our Java-specific suggestions that follow.

### Java requirementsDirect link to heading(java-requirements)

We require Java 1.8 and JDK 11 for code analysis. If Java, JRE, or JDK are unavailable, the Qwiet CLI will automatically download and install JRE 1.8 and JDK 11 to the **$HOME/.shiftleft** directory.

### Analysis time outsDirect link to heading(analysis-time-outs)

If your analysis times out, you can try adjusting the memory allocated to the scan.

First, set the `SL_CPG_OPTS` environment variable as follows:

Set `-Xmx` to the max RAM available on the workstation running Qwiet. For large projects \(e.g., those with over 500,000 lines of code\), we ask for a minimum of 16 GB RAM.

After you set `SL_CPG_OPTS`, re-run the analysis and check the verbose log to make sure that the change is taking effect \(ignore duplicate `-Xms` values\):

The **libplugin analyze** and **generate** steps should have memory-related settings.

At the end of the log, you can also see memory usage information; in the example below, the analysis used 24 GB RAM:

To analyze your compiled Java application, run:

The file path modification so that Qwiet's works correctly. **Note:** Qwiet only supports the use of one correction, so this approach may not work for multi-module projects

`--java`

The location of the application's `.jar` or .`war` file to be analyzed

See the [CLI reference](../../../../sast-and-sca/cli/reference/analyze.md) for additional `sl analyze` options.

If you're using a templating framework like JavaServer Pages \(JSP\), the templates are included in the `.jar` / `.war` file analyzed.

### SCADirect link to heading(sca)

To [identify open-source vulnerabilities](../../../../sast-and-sca/prezero/oss-vulnerabilities.md), Qwiet AI by Harness automatically searches for build manifests in the project path you provided when running `sl analyze`. However, depending on how your project repo is structured, you may need to provide `--oss-project-dir <project-path>` so that Qwiet AI by Harness can identify where your dependencies are located.

## Additional parametersDirect link to heading(additional-parameters-1)

The analysis accepts additional parameters after a double hyphen `--`. Such parameters, if valid, are passed directly to the Java plugin.

## Combining multiple artifacts for analysisDirect link to heading(combining-multiple-artifacts-for-analysis)

You can combine multiple `.jar` files for analysis by Qwiet AI by Harness as follows:

Note that you can include `--dep` as many times as needed:

## Tagging results with your branch nameDirect link to heading(tagging-results-with-your-branch-name-1)

## MemoryDirect link to heading(memory-1)

## Source code viewDirect link to heading(source-code-view)

The Qwiet Dashboard's findings list can include URLs that, when used, will [direct you](../../../../sast-and-sca/prezero/ui/application-details/settings.md) to the specific source code lines where the vulnerability occurs.

However, to leverage Qwiet's source code view with Java applications, you **must** by passing `--vcs-prefix-correction` flag to `sl analyze` \(e.g., `--vcs-prefix-correction "*=src/main/java"`\). Qwiet AI by Harness uses the byte code, not the source code, for analysis, so you'll need to provide additional information about your file path structure to ensure that Qwiet AI by Harness generates the links properly.

## TroubleshootingDirect link to heading(troubleshooting-1)

### Java requirementsDirect link to heading(java-requirements-1)

We require Java 1.8 for code analysis. If Java or JRE is unavailable, the Qwiet CLI will automatically download and install JRE 1.8 to the **$HOME/.shiftleft** directory. You can confirm the JRE download in the verbose log:

### Analysis time outsDirect link to heading(analysis-time-outs-1)

If your analysis times out, there are two things to try:
1. Adjusting the memory allocated to the scan
2. Tuning your whitelist or blacklist

#### Adjusting the memory allocated to the scanDirect link to heading(adjusting-the-memory-allocated-to-the-scan)

#### Tuning your whitelist or blacklistDirect link to heading(tuning-your-whitelist-or-blacklist)

If setting the `SL_CPG_OPTS` environment variable isn't fixing the problem, then you can tune the project's whitelist and blacklist.

Building a CPG is a resource-intensive process. Qwiet can analyze many frameworks and libraries, but it helps to focus on specific frameworks or namespaces. For example, few are interested in viewing static analysis reports for open source \(OSS\) libraries; thus, OSS libraries are pre-annotated and blacklisted by default.

However, your app may use libraries that haven't yet been blacklisted. For example, you might be using internal libraries common to your applications. Instead of reporting the same vulnerabilities in these libraries across all of your applications, it may make sense to blacklist these so that your findings list is more focused and actionable for your developers.

You can see if your project will benefit from whitelisting by looking for **DEBUG Not replacing** in your logs:

If you see 500\+ occurrences of such a message, your project is a good candidate.

To manipulate your whitelist/blacklist, please contact Qwiet, making sure to provide:
- Your org id
- Your app name
- Your verbose logs

Qwiet will inform you about the amount of time required for this work.

### VCS prefix correctionsDirect link to heading(vcs-prefix-corrections)

You must modify the VCS URL that Qwiet AI by Harness sets by default for Java apps. To do this, include the following flag with `sl analyze`:

Similarly, for Scala projects, use:

Qwiet AI by Harness currently cannot support multi-module repos where the `src` directory contains multiple separate modules. In such cases, we recommend using the API and applying a transformation script to fix the source code path.

| [Previous Groovy \(Beta\)](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/groovy.md) | [Next JavaScript/TypeScript](../../../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/javascript.md) |

Last updated 2 months ago

Was this helpful?
```bash
sl analyze --tag branch=$(git symbolic-ref --short HEAD)
```
```bash
export SL_CPG_OPTS="-J-Xms2g -J-Xmx7g"
```
```bash
[TRACE] args [/home/vsts/.shiftleft/jre/bin/java -Xms256m -Xms2g -Xmx6g -jar /home/vsts/.shiftleft/libplugin-latest.jar analyze /tmp/shiftleft-638314335/libplugin-state524922089 --]
...
[TRACE] args [/home/vsts/.shiftleft/jre/bin/java -Xms256m -Xms2g -Xmx6g -jar /home/vsts/.shiftleft/libplugin-latest.jar generate /tmp/shiftleft-638314335/libplugin-state524922089 --]
```
```
2020-12-21 15:19:19.793 [javasrc2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 18287 / 22905
2020-12-21 15:19:24.795 [javasrc2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 19912 / 22905
2020-12-21 15:19:29.861 [javasrc2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 2190 / 23290
2020-12-21 15:19:34.864 [javasrc2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 3299 / 23290
2020-12-21 15:19:39.866 [javasrc2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 4307 / 23290
2020-12-21 15:19:44.868 [javascr2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 5508 / 23290
2020-12-21 15:19:49.875 [javasrc2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 6794 / 23290
2020-12-21 15:19:54.877 [javasrc2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 8082 / 23290
2020-12-21 15:19:59.879 [javasrc2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 10082 / 23290
2020-12-21 15:20:04.881 [javasrc2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 11237 / 23290
```
```bash
sl analyze --app <name> --vcs-prefix-correction "*=src/main/java" --java [<path-to-JAR/WAR>]
```
```bash
sl analyze --app YOUR_APP --vcs-prefix-correction "*=src/main/java" --dep dependency.jar --java main.jar
```
```bash
sl analyze --app YOUR_APP --vcs-prefix-correction "*=src/main/java" --dep dependency1.jar --dep dependency2.jar --dep dependency3.jar --java main.jar
```
```
[TRACE] Looking for prefix:(jre-) suffix:(.tar.gz)
[TRACE] removed 0 files
[TRACE] extracting /home/vsts/.shiftleft/jre172685618
[TRACE] extracting /home/vsts/.shiftleft/jre172685618/lib
[TRACE] extracting /home/vsts/.shiftleft/jre172685618/lib/resources.jar
[TRACE] extracting /home/vsts/.shiftleft/jre172685618/lib/logging.properties
```
```bash
[TRACE] args [/home/vsts/.shiftleft/jre/bin/java -Xms256m -Xms2g -Xmx6g -jar /home/vsts/.shiftleft/libplugin-latest.jar analyze /tmp/shiftleft-638314335/libplugin-state524922089 --]

...

[TRACE] args [/home/vsts/.shiftleft/jre/bin/java -Xms256m -Xms2g -Xmx6g -jar /home/vsts/.shiftleft/libplugin-latest.jar generate /tmp/shiftleft-638314335/libplugin-state524922089 --]
```
```
2020-12-21 15:19:19.793 [java2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 18287 / 22905
2020-12-21 15:19:24.795 [java2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 19912 / 22905
2020-12-21 15:19:29.861 [java2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 2190 / 23290
2020-12-21 15:19:34.864 [java2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 3299 / 23290
2020-12-21 15:19:39.866 [java2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 4307 / 23290
2020-12-21 15:19:44.868 [java2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 5508 / 23290
2020-12-21 15:19:49.875 [java2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 6794 / 23290
2020-12-21 15:19:54.877 [java2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 8082 / 23290
2020-12-21 15:19:59.879 [java2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 10082 / 23290
2020-12-21 15:20:04.881 [java2cpg-jvm-monitor] DEBUG Memory used/committed (MB): 11237 / 23290
```
```
2020-12-21 15:17:00.583 [main] DEBUG N2020-12-21 15:17:00.682 [main] DEBUG Not replacing: /tmp/java2cpg_class3799848926187001016/io/netty/util/concurrent/GlobalEventExecutor$1.class
```
```bash
--vcs-prefix-correction "*=/src/main/java"
```
```bash
--vcs-prefix-correction "*=/src/main/scala"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to analyze your applications written in Java using Qwiet AI by Harness. It assumes that you have already [set up and authenticated](../../../../sast-and-sca/getting-started/quickstart/setup.md) with Qwiet.