---
title: "2023-updates"
path: /sast-and-sca/software-updates/2023-updates.md
depth: 2
in_degree: 1
out_degree: 20
images_b64: 0
---
## DecemberDirect link to heading(december)

**Highlights:** general availability for Python 3.10 and later, severity for OSS findings on the applications list page

### What's newDirect link to heading(whats-new)
- **General availability for Python 3.10 and later**: Support for applications written in Python 3.10 or later is now generally available. Use the `--pythonsrc` command-line flag. See [this article](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/python.md) for additional details.
- **OSS findings severities on the applications list page**: OSS findings on the applications list page now include a breakdown by severity, allowing the user to grasp the overall severity of applications findings without the need to dive deeper into the application details page.

## NovemberDirect link to heading(november)

**Highlights:** new Qwiet AI by Harness dashboard, exclude option for PHP, and syntax highlighting for code examples

### What's newDirect link to heading(whats-new-1)
- **Qwiet AI by Harness dashboard**: The new dashboard and landing page provides a beautiful, filterable, and interactive sankey chart that shows findings across teams, applications, and severity. It also includes a findings over time graph, and several other data points.
- **PHP exclusions**: When analyzing a PHP application, you can now exclude files and directories. Use the `--exclude` or `--exclude-regex` options.
- **Syntax highlighting for code examples**: Code examples found in findings descriptions and other parts of the Qwiet AI by Harness web console now include syntax highlighting. This makes the code easier to read and follow, in order to understand the finding and possible solutions faster.

## OctoberDirect link to heading(october)

**Highlights:** updates to C\#, auto-language detection and project name inferences, and resetting personal access tokens

### What's newDirect link to heading(whats-new-2)
- **C\#**: Qwiet AI by Harness now supports using full *and* relative file paths when [users submit the --ignore-project flag](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md) to exclude projects from the scan.
- **Auto-language detection and project name inference**: When using the `sl analyze` command, you no longer have to include the project name or language; Qwiet AI by Harness will auto-detect both pieces of information from your project. That is, `sl analyze --app AppName --python <path/to/code>` becomes `sl analyze <path/to/code>`. See [Your first code analysis](../../sast-and-sca/getting-started/quickstart/quickstart.md) for additional information.
- **Reset personal access tokens**: Users can now [reset their personal access tokens](../../sast-and-sca/prezero/integrations/tokens.md).

## SeptemberDirect link to heading(september)

**Highlights:** updates to Go, Python, SBOM export, Docker image, and UI

### What's newDirect link to heading(whats-new-3)
- **Go**: Qwiet AI by Harness now supports the [analysis of applications written in Go 1.21](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/golang.md).
- **Python**: Users submitting [applications written in Python 3.10 \(or later\)](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/python.md) can have Qwiet AI by Harness ignore specific file paths and directories during code analysis.
- **SBOM export**: We have updated the [SBOM](../../sast-and-sca/prezero/ui/application-details/sbom.md) that Qwiet AI by Harness generates for your application to include the number of exploitable CVEs.
- **Docker image for Qwiet AI by Harness integration**: We have released a [Docker](../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/docker.md) image compatible with machines built on ARM64 architecture.
- **Qwiet AI by Harness UI**: Our [updated UI](../../sast-and-sca/prezero/ui/application-overview.md) is now generally available; at this time, all users will be migrated to the UI, and the classic UI is no longer available.

## AugustDirect link to heading(august)

**Highlights:** security issues, support for ASP.NET apps, improved secrets detection, SBOM exports, updated Qwiet AI by Harness UI, Qwiet the Noise

### What's newDirect link to heading(whats-new-4)
- **Security issues**: Qwiet AI by Harness now displays [security issues](../../sast-and-sca/prezero/security-issues.md) for every application you submit for analysis. These findings are instances of problematic code in applications that help you identify bad practices and potential problems that could result in vulnerabilities. These issues may not currently affect the security of your application, but they could become problematic in the future. Qwiet AI by Harness enables security issues for new accounts, but admins can enable this feature for existing users under org settings.
- **Support for ASP.NET Core apps**: Qwiet AI by Harness is now compatible with [apps using the ASP.NET Core framework](../../sast-and-sca/getting-started/prerequisites.md).
- **Secrets detection**: Qwiet AI by Harness has improved its [secrets](../../sast-and-sca/prezero/secrets.md) detection functionality; it no longer treats data structures as sensitive if one of the fields/members are deemed sensitive. Instead, Qwiet AI by Harness tracks the sensitive fields/member, resulting in fine-grained results and fewer false positives.
- **SBOM exports**: For each application submitted to Qwiet AI by Harness, you can [export the SBOM](../../sast-and-sca/prezero/ui/reporting.md) generated by Qwiet AI by Harness in various standards and formats, including CycloneDX and SPDX.
- **Updated Qwiet AI by Harness UI**: We have released a [new design for the Qwiet AI by Harness UI](../../sast-and-sca/prezero/ui/application-overview.md)\! You can now choose between the existing interface and the newly released one. Click **Try our new design** on the bottom-right of the UI to try out the new design. Return to the current version at any time by clicking **Back to the classic design**.
- **Qwiet the Noise**: we've introduced a [Qwiet the Noise](../../sast-and-sca/prezero/ui/application-details/findings.md) button, which can help you focus on the most pressing issues. Toggling this button on applies the following filters:
 - Vulnerabilities: filters for vulnerabilities of critical or high severity;
 - OSS vulnerabilities: filters for OSS vulnerabilities of critical or high severity that are also reachable and exploitable.

You can find the Qwiet the Noise button by opening up your application and going to **Findings** > **Vulnerabilities** \(or **OSS Vulnerabilities**\). The toggle is next to the filters.

## JulyDirect link to heading(july)

**Highlights:** CWE reports, new features for analysis of C\# application

### What's newDirect link to heading(whats-new-5)
- **CWE report:** Qwiet AI by Harness now [generates a CWE report](../../sast-and-sca/prezero/ui/reporting.md) every time you submit an application for analysis. The CWE report displays a complete list of the CWEs present in your application and the associated findings that introduce the issue. In addition to viewing the report in the Qwiet AI by Harness dashboard, you can export it in PDF or HTML.
- **Identification of C\# licenses:** The Qwiet AI by Harness licensing detection feature now [supports the detection of licenses used in NuGet packages](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md) to help you manage the legal risks regarding your OSS package/library usage.
- **Ignoring C\# projects in scans:** When submitting a C\# application for analysis, you can [use the --ignore-project flag](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md) to exclude one or more associated projects \(e.g., test projects\) from being scanned and improve the performance of Qwiet AI by Harness.

## JuneDirect link to heading(june)

**Highlights:** new support for PHP, OSS licensing information and checks in build rules, and EPSS score and exploitability status filters

### What's newDirect link to heading(whats-new-6)
- **PHP**: We are pleased to announce beta support for [applications written using PHP](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/php.md).
- **OSS licensing information**: Qwiet AI by Harness now includes detailed licensing information in the SBOM it generates to help you manage the legal risks regarding your OSS package/library usage. You can view the licensing information for the OSS packages leveraged by your application in the [SBOM report or via API](../../sast-and-sca/prezero/licenses.md).
- **Licensing checks in build rules**: We've updated our build rules features so that you can write [build rules that check the licenses used](../../sast-and-sca/prezero/customization/build-rules-v2.md); if a developer uses a package with a licensing model that introduces a conflict given how you bring your application to market, the build will fail.
- **Filtering by EPSS score**: When reviewing scan results yielding OSS vulnerabilities in the Qwiet AI dashboard, you can [filter based on a finding's EPSS score](../../sast-and-sca/prezero/oss-vulnerabilities.md).
- **Filtering by exploitability status**: You can [filter OSS vulnerability findings using the exploitability filter](../../sast-and-sca/prezero/oss-vulnerabilities.md); this allows you to identify findings with known exploits and those with no known exploits.

## MayDirect link to heading(may)

**Highlights:** new application reporting features, expanded support for Python applications, and the launch of Qwiet AI Services

### What's newDirect link to heading(whats-new-7)
- **Application Reporting**: We have introduced a [dedicated reporting section](../../sast-and-sca/prezero/ui/reporting.md) for each application you submit for analysis by Qwiet AI. This section allows you to view the software bill of materials \(SBOM\), view and download OWASP 2021 and OWASP 2017 information for your application, and download a report to check your application's compliance with PCI DSS requirements.
- **Python**: We are pleased to announce beta support for applications written using [Python 3.10 and later](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/python.md).

## AprilDirect link to heading(april)

**Highlights:** Blacklight, OWASP reports via API, CVSS filtering, improvements to the `bestfix` script, and updates to our docs site

### What's newDirect link to heading(whats-new-8)
- **Blacklight**: Qwiet AI's new [Blacklight](../../sast-and-sca/prezero/oss-vulnerabilities.md) feature shows you up-to-date OSS vulnerability information, including those found in your containers. For each identified vulnerability, Qwiet AI displays the dates the vulnerability was reported, the source providing a proof of concept of the exploit, and the availability of the exploit \(e.g., public, private, or commercial\). The dashboard also shows the vulnerability's Exploit Prediction Score System \(EPSS\) score, helping you focus on findings with high EPSS and CVSS scores.
- **OWASP reports via API**: You can now \(in either HTML or PDF format\) via the Qwiet AI API.
- **CVSS filtering**: When reviewing [OSS vulnerabilities](../../sast-and-sca/prezero/oss-vulnerabilities.md) \(including those for [containers](../../sast-and-sca/prezero/containers.md)\), you can filter for issues by setting the CVSS score range. The dashboard will then display all issues whose score falls into the set range. This feature is under Advanced Filters.
- **Update to the**`bestfix`**utility**: We've updated our `bestfix` utility, which provides remediation and scan improvement suggestions for your application's key the Qwiet AI by Harness findings, to print PDF reports for your convenience.
- **Updated documentation**: We have refreshed [our docs site](https://docs.shiftleft.io/). In addition to updated styling, we have fixed and improved the search feature, fixed usage issues \(including, but not limited to, those involving code blocks, navigation bars, and text displays\), improved navigation markers, and launched a mobile-friendly version of the site.

## FebruaryDirect link to heading(february)

**Highlights:** ShiftLeft CORE is now Qwiet AI Qwiet AI by Harness, updated support for applications written in C\# and Python

### What's newDirect link to heading(whats-new-9)
- **ShiftLeft is now QwietAI**: We are pleased to announce that [ShiftLeft is now QwietAI](https://qwiet.ai/lets-make-some-noise-for-qwiet-ai-stuart-mcclure-qwiet-ai-ceo/), reflecting our product's ability to reduce noise for your AppSec and DevSecOps teams and allowing them to focus on the results that matter the most to your application's security. We've also changed the name of our platform to Qwiet AI by Harness. This name better reflects the preventative nature of the work we help you do: finding zero-day and pre-zero-day vulnerabilities.
- **AI learning**: Qwiet AI by Harness now features [AI-powered detection of vulnerabilities](../../sast-and-sca/prezero/ml-findings.md) in your Java code. Our security researchers generate policy definitions, using knowledge from Qwiet AI by Harness machine learning model to help define rules and dynamic policies. The model focuses especially on your in-house or custom third-party libraries. Qwiet AI by Harness then tags these vulnerabilities for review on the dashboard.
- **Updated C\# support**: We have to include those written using C\# 11.
- **Updated Python support**: We have [updated our Python support](../../sast-and-sca/getting-started/prerequisites.md) to include applications written using Python 3.9 and earlier.

| [Previous 2024](../../sast-and-sca/software-updates/2024-updates.md) | [Next 2022](../../sast-and-sca/software-updates/2022-updates.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.