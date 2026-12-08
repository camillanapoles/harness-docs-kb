---
title: "check-environment"
path: /sast-and-sca/cli/reference/check-environment.md
depth: 3
in_degree: 5
out_degree: 2
images_b64: 0
---
## UsageDirect link to heading(usage)

```
sl check-environment
```
### Checking language-specific optionsDirect link to heading(checking-language-specific-options)

You can check your environment for language-specific configurations as follows:

```
sl check-environment [command options]
```
#### Command optionsDirect link to heading(command-options)

**Command Option**

**Configuration to check**

`--c`

Check information regarding your C/C\+\+ environment

`--dotnet`

Check information regarding your .NET environment

`--go`

Check information regarding your Go environment

`--jvm`

Check information regarding your JVM environment

`--js`

Check information regarding your JavaScript environment

`--jssrc`

Check information regarding your JavaScript \(source\) environment

`--kotlin`

Check information regarding your Kotlin environment

`--ocular`

Check information regarding your Ocular installation

`--php`

Check information regarding your PHP environment

`--python`

Check information regarding your Python environment

`--ruby`

Check information regarding your Ruby environment

#### ExampleDirect link to heading(example)

If you run `sl check-environment` with the `--jvm` flag, you will see information related to your Java installation:

You can check for multiple language-specific configurations by including multiple command options \(e.g., `sl check-environment --jvm --go`\).

| [Previous sl check-analysis v2](../../../sast-and-sca/cli/reference/check-analysis-v2.md) | [Next sl count-lines](../../../sast-and-sca/cli/reference/count-lines.md) |

Last updated 2 months ago

Was this helpful?
```
==== JAVA ====
java version "10.0.1" 2018-04-17
Java(TM) SE Runtime Environment 18.3 (build 10.0.1+10)
Java HotSpot(TM) 64-Bit Server VM 18.3 (build 10.0.1+10, mixed mode)
JDK: ✓ exists
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The `check-environment` feature allows you to obtain information about your environment, including:
- Operating system name and version
- Whether your Qwiet config exists.
- Your network connectivity \(e.g., whether you can reach the CDN and APIs\)
- The Qwiet artifacts on your machine