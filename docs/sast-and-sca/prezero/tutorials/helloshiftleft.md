---
title: "helloshiftleft"
path: /sast-and-sca/prezero/tutorials/helloshiftleft.md
depth: 3
in_degree: 2
out_degree: 3
images_b64: 0
---
## PrerequisitesDirect link to heading(prerequisites)

If you haven't already, [install](../../../sast-and-sca/getting-started/quickstart/setup.md) Qwiet AI by Harness.

To get HelloShiftLeft, you can clone [its repo](https://github.com/ShiftLeftSecurity/HelloShiftLeft) by running `git clone https://github.com/ShiftLeftSecurity/HelloShiftLeft.git` in the Terminal/Bash.

**You must have the Java 8 SDK installed to use HelloShiftLeft.**

## Step 1: Build HelloShiftLeftDirect link to heading(step-1-build-helloshiftleft)

Build the HelloShiftLeft sample app using [Maven](https://maven.apache.org/install.md) by running `mvn clean package` \(you can also use another build tool of your choice\). You can expect the "BUILD SUCCESS" message to be printed to the Terminal/Bash if this is successful\).

## Step 2: Run Qwiet AI by HarnessDirect link to heading(step-2-run-qwiet-ai-by-harness)

To ngsast the code for HelloShiftLeft, run `sl analyze --app HelloShiftLeft --wait --java target/hello-shiftleft-0.0.1.jar`. You will see the following output:

```
[INFO] initialized gRPC logging connection to api.shiftleft.io:443
libplugin version 0.4.112 (72b9cabfb52b34ca9bf058f464361a76c50cde89)
libplugin version 0.4.112 (72b9cabfb52b34ca9bf058f464361a76c50cde89)
Shiftleft CLI 2020-06-10T19:24:55.946Z Copying Target File /HelloShiftLeft/target/hello-shiftleft-0.0.1.jar
[INFO] Uploading to secure tenant namespace
[INFO] Result file is /var/folders/8t/z2j...gp/T/shiftleft-78...70/output/HelloShiftLeft443117933
[INFO] Uploading to secure tenant namespace

 31.85 MB / 31.85 MB [==================================================================] 100.00% 17.27 MB/s 1s

... Done. Submitted for analysis
Waiting for analysis to finish. Press ctrl+c to cancel.
Progress: 14%
...
Progress: 100%
Done. Load the following URL in your browser:
https://app.shiftleft.io/findingsSummary/HelloShiftLeft?apps=HelloShiftLeft&isApp=1
The Scan ID for application HelloShiftLeft is: 1
```
## Step 3: View your resultsDirect link to heading(step-3-view-your-results)

Per the instructions printed to the Terminal/Bash, open up the URL provided. This will bring you to the Qwiet Dashboard, where you will see a summary of the vulnerabilities identified.

| [Previous Tutorials](../../../sast-and-sca/prezero/tutorials.md) | [Next Scan Multi-Language Repositories in GitHub](../../../sast-and-sca/prezero/tutorials/multi-language-repos.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows how Qwiet AI by Harness works using the HelloShiftLeft sample application.