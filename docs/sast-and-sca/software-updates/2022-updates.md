---
title: "2022-updates"
path: /sast-and-sca/software-updates/2022-updates.md
depth: 2
in_degree: 2
out_degree: 26
images_b64: 0
---
## 6 DecemberDirect link to heading(id-6-december)

**Highlights:** support for C/C\+\+ apps, Go updates, secrets configuration updates, SCA for containers, and the `bestfix` utility

### What's newDirect link to heading(whats-new)
- C/C\+\+: We have added beta support for the analysis of [applications written in C/C\+\+](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c.md).
- Go: We've updated Qwiet AI by Harness to now [support the use of Go 1.19](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/golang.md).
- Secrets: We have added granular control over how Qwiet AI by Harness scans for and identifies [secrets](../../sast-and-sca/prezero/secrets.md). You can now enable/disable the identification of secrets and set your entropy at the: level; Organization level -- you can set these values by updating your organization's or modifying just the .
- Software composition analysis \(SCA\) for containers: is now out of beta and is generally available.
- The `bestfix` utility: We've added a tutorial on using the bestfix script, which provides remediation and scan improvement suggestions for your application's key the Qwiet AI by Harness findings.

## 1 NovemberDirect link to heading(id-1-november)

**Highlights:** experimental support for Razor Pages, changes to finding statuses in the dashboard

### What's newDirect link to heading(whats-new-1)
- **Support for Razor Pages:** We're pleased to announce our experimental feature [supporting Razor Pages submitted as part of your C\# project](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md). We currently support only `*.cshtml` files with `@page` directives, though full support for all `*.cshtml` files is forthcoming.
- **Findings status values:** We've made several changes to [how finding statuses work in the dashboard](../../sast-and-sca/prezero/ui/application-details/findings.md):
 - We've added an **open** status value, which indicates that you have not changed the status value of the finding. The statuses available are now: **Open**, **Fixed**, **Ignored**, **3rd Party**.
 - By default, the dashboard's findings screens \(e.g., **Vulnerabilities**, **OSS Vulnerabilities**, etc.\) only show findings with a status of **Open**. Any findings with a different status \(**Fixed**, **Ignored**, **3rd Party**\) will be hidden until you change the status value filter.

## 3 OctoberDirect link to heading(id-3-october)

**Highlights:** required commenting, dashboard updates, JavaScript flags, C\# analyses without .NET 5.0, and scan metadata

### What's newDirect link to heading(whats-new-2)
- **Comments when setting a finding status to ignored:** We've added a check to Qwiet AI by Harness so that anyone must also add a comment to the finding that includes an explanation \(this requirement applies regardless of whether you update the finding via API or the dashboard\).
- **Dashboard updates**
 - **Last login timestamp:** We have updated the [Organization > Manage Users page in the dashboard](../../sast-and-sca/prezero/ui/organizations.md) to display each user's Last Login information.
 - **New 3rd party finding status:** In the dashboard, you can now . This allows you to indicate that the finding is in a third-party library, not your source code.
 - **Containers SCA:** The application summary and application overview on the Qwiet dashboard now display in-depth OSS information for [container vulnerabilities](../../sast-and-sca/prezero/containers.md).
- **JavaScript:** By default, Qwiet AI by Harness now includes HTML files in all [JavaScript analyses](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/javascript.md); you can, however, disable this by including the --exclude-html flag when running sl analyze.
- **C\# without .NET 5.0 runtime:** We have added instructions on [analyzing C\# applications](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md) if you're running Qwiet AI by Harness on a machine without the required runtimes installed.
- **Scan metadata:** the Qwiet UI displays comprehensive metadata information regarding the composition of your application \(if you're unfamiliar with how Qwiet defines certain concepts, please see our [metadata definitions in the documentation](../../sast-and-sca/prezero/ui/application-details/summary.md)\).

## 1 AugustDirect link to heading(id-1-august)

**Highlights:** Go 1.18, updates to build rules v2, continuous SCA, dashboard updates

### What's newDirect link to heading(whats-new-3)
- **Go**: we have updated Qwiet Core to support the [analysis of applications written using Go 1.18](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/golang.md).
- **Build rules v2**: our [build rules v2](../../sast-and-sca/prezero/customization/build-rules-v2.md) feature now supports the use of OWASP Top 10 - 2021 tags and severity ratings based on CVSS 3.1 scores:
 - Low: 0.1-3.9
 - Medium: 4.0-6.9
 - High: 7.0-8.9
 - Critical: 9.0-10.0
- **Continuous SCA**: the feature alerts you regarding new OSS vulnerabilities after you've scanned your application. Qwiet monitors for the discovery and inclusion of new issues; if there are, you'll see a notification indicating such under the dashboard's OSS Vulnerabilities tab. You should then rescan your application to populate the results to the dashboard.
- **Dashboard updates**: we've updated the [Qwiet dashboard](../../sast-and-sca/prezero/ui/application-overview.md) with the following changes:
 - The applications overview page, which lists all of the applications associated with your org, now features graphical representations of the findings by type and severity
 - The new Organizations page allows you to see your user profile information and \(if you're an admin\) manage your org users and teams
 - The findings listed in the dashboard now support the use of CVSS 3.1 and OWASP Top 10 - 2021 tags.

## 12 JulyDirect link to heading(id-12-july)

**Highlights:** C\# improvements, Kotlin improvements, dashboard updates, and updates to the VS Code extension.

### What's newDirect link to heading(whats-new-4)
- **Analyzing C\# applications**: we have updated `csharp2cpg` so that you are [no longer required to build your C\# application](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md) before submitting it to Qwiet for analysis, though we still recommend doing so.
- **Analyzing Kotlin applications**: We have added the [following flags](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/kotlin.md), which you can use during the analysis of Kotlin applications:
 - `--classpath <path>`: adds a path to the classpath used by the compiler during analyses;
 - `--gradle-project-name <name>`: the Gradle configuration name to be used when downloading dependencies;
 - `--gradle-configuration-name <name>`: the Gradle project name to be used when downloading dependencies;
 - `--ignore-path <path>`: the path to add to the list of directories that Qwiet will ignore during analyses.
- **Dashboard updates**: we have updated the dashboard with the following improvements:
 - The [application summary view](../../sast-and-sca/prezero/ui/application-overview.md) now includes additional visual displays \(e.g., additional graphs alongside numeric indicators\) to streamline the presentation of your data.;
 - The [dashboard overview](../../sast-and-sca/prezero/ui/application-overview.md) now features two additional tabs:
  - [App Groups](../../sast-and-sca/prezero/ui/application-overview.md) allow you to view and manage your app groups;
  - [Teams](../../sast-and-sca/prezero/ui/application-overview.md) enable you to manage the teams you've created, as well as the apps and users assigned to those teams.
 - [Filtering by sources and sinks](../../sast-and-sca/prezero/ui/application-details/findings.md): When reviewing the data flow for individual findings, you can now select a specific source and sink to filter by; this allows you to triage vulnerabilities faster and determine which findings your code fixes would affect.
- **Updated VS Code extension**: We've updated the [VS Code extension](../../sast-and-sca/prezero/integrations/vs-code-extension.md), making UI updates and adding several options to the Command Palette.

## 6 JuneDirect link to heading(id-6-june)

**Highlights:** custom reports, API updates, JavaScript optimization, Qwiet AI by Harness Extension for VS Code, and policy updates

### What's newDirect link to heading(whats-new-5)
- **Custom reports when running**`sl check-analysis`**:** We've added , which allows you better control how the [build rules](../../sast-and-sca/prezero/customization/build-rules-v2.md) reports this command generates appear.
- **API updates:** We have added a series of endpoints to the Qwiet API, including:
 - A series of that allow users to:
  - Check a scan against a set of rules \(using another scan as a reference\)
  - Set the status of one or more findings
  - Set the assignee for a finding
  - Get scan information from a specific branch
 - An endpoint that returns a PCI-DSS report for a particular scan
- **JavaScript optimization:** We've added a feature that allows [JavaScript](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/javascript.md) users to optimize project dependencies during transpilation \(i.e., reduce dependencies to the minimal set that's required to transpile the JS/TS code\), which may result in faster execution times.
- **Qwiet AI by Harness Extension for VS Code:** We are pleased to announce that our [extension for VS Code](../../sast-and-sca/prezero/integrations/vs-code-extension.md) is now [available in the Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=Qwiet.shiftleft-core). This extension allows you to run a pre-commit check to identify secrets in your code and analyze your application for security vulnerabilities, all within your IDE.
- **Policies:** In addition to the existing default policies, we now offer [one that includes the default policy, sensitive data dictionary, and best practice guidelines](../../sast-and-sca/prezero/customization/policies/best-practices.md). With this policy, Qwiet will show findings that are violations of best practices violations and attacker-reachable findings.

## 1 MayDirect link to heading(id-1-may)

**Highlights:** VS Code extension, a new ability for team admins to add apps, docs for SAML/SSO integration

### What's newDirect link to heading(whats-new-6)
- **Qwiet AI by Harness Extension for VS Code:** We are pleased to announce that our [extension for VS Code](../../sast-and-sca/prezero/integrations/vs-code-extension.md) is currently in beta. This extension allows you to run a pre-commit check to identify secrets in your code and analyze your application for security vulnerabilities, all within your IDE. If you're interested in this extension, please [contact ShiftLeft](mailto:support@shiftleft.io).
- **Team admin rights:** We have updated the rights assigned to those who are team admins. Team admins can now add applications to the teams to which they are assigned; they can also move apps among their teams.
- **SAML and SSO:** If you're looking into configuring a SAML 2.0 integration so that users can log into Qwiet with single-sign on, we've [documented the end-to-end process](../../sast-and-sca/prezero/integrations/saml.md).

### Reminder: ShiftLeft's domain name changeDirect link to heading(reminder-shiftlefts-domain-name-change)

By 1 August 2022, we will have completed . Please ensure that your scripts, SAML/SSO configuration, and other Qwiet integrations are using the new domain.

## 1 MarchDirect link to heading(id-1-march)

**Highlights:** Default branches, dependencies reports, and improved scan details

### What's newDirect link to heading(whats-new-7)
- **Default branches:** we have added the ability to [set a default branch](../../sast-and-sca/prezero/ui/application-overview.md) in the Qwiet Dashboard. Once a user selects a default branch, Qwiet will automatically show the user scan results from that branch instead of results from the latest scan.
- **Dependencies reporting:** with the Qwiet Dashboard, you can now obtain a , as well as CVE IDs to help you find information about security issues that can result from the use of the dependency.
- **Scan details:** the [scan details section of the dashboard](../../sast-and-sca/prezero/ui/application-overview.md) provides information about the scan that's useful for auditing and troubleshooting/support. We've updated this portion of the dashboard to display additional information.
- **Documentation updates:** we've added several tutorials, including:
 - A walkthrough of [how to use our `/tokens` endpoints](../../sast-and-sca/prezero/api/tokens.md)
 - A guide on [creating service tokens for CI usage](../../sast-and-sca/prezero/api/service-ci-tokens.md)
 - A walkthrough of [how to scan OWASP Juice Shop](../../sast-and-sca/prezero/tutorials/juiceshop.md) with Qwiet AI by Harness, which you can leverage to analyze other complex JavaScript apps

## 1 FebruaryDirect link to heading(id-1-february)

**Highlights:** SCA for Python and Go, updated build rules, additional Java support, refreshed API documentation, new access token types, Dashboard updates, and interactive remediation

### What's newDirect link to heading(whats-new-8)
<details>
<summary>Menu</summary>

- **Intelligent SCA for Python and Go:** we are pleased to announce full [SCA support](../../sast-and-sca/prezero/oss-vulnerabilities.md) for Python applications, as well as beta support for SCA for Go packages.
- **Build Rules v2:** we have made many under-the-hood changes designed to improve the performance of our [build rules functionality](../../sast-and-sca/prezero/customization/build-rules-v2.md). However, you'll notice two things:
 - Build rules can now be used to fail builds with open-source vulnerabilities
 - You'll always see a report of the results printed whenever you execute build rules \(previously, you had to pass in a `--report` flag when [running sl check-analysis](../../sast-and-sca/cli/reference/check-analysis-v2.md) to view the report\).
- **Java:** we've expanded our support of [Java applications](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/java.md) to include those written using Java 14, 15, and 17.
- **API documentation:** we've revamped our [API documentation](../../sast-and-sca/prezero/api/api.md), expanding on the endpoint descriptions, adding sample values, and linking to Postman Collections that you can use to test the endpoints.
- **Service account and CI tokens:** Qwiet now supports the , which can then, in turn, be used to create [CI tokens](../../sast-and-sca/prezero/integrations/tokens.md). The CI tokens can then be used for automated pipelines in which Qwiet runs for additional security, since they do not grant the bearer any extraneous permissions.
- **Scan details:** we've updated the dashboard to [display extended metadata regarding the scan](../../sast-and-sca/prezero/ui/application-overview.md), which is useful for debugging and troubleshooting issues that may arise during the code scanning process.
- **Updated vulnerability descriptions:** we've improved the [vulnerability descriptions](../../sast-and-sca/prezero/ui/application-details/findings.md) we display to include a detailed explanation of the root cause, show developers what not to do, and why the code as-is leads to a vulnerability. The new descriptions also include actionable steps that help developers implement best practices and language-specific code samples that will eliminate the issue.
- **General dashboard updates:** we've released several improvements to the dashboard, including:
 - The ability to switch the specific branch for the application whose results you're viewing
 - Additional sorting parameters \(e.g., scan time\)
 - Quick links that make it easy to get in touch with our support team, talk to our sales representatives, and upgrade your Qwiet subscriptions
- **Interactive remediation:** the [interactive remediation feature](../../sast-and-sca/cli/reference/remediation.md) allows developers to declare findings and patterns that Qwiet AI by Harness should account for when analyzing code, allowing them to customize the tool as needed.

</details>


| [Previous 2023](../../sast-and-sca/software-updates/2023-updates.md) | [Next 2021](../../sast-and-sca/software-updates/2021-updates.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.