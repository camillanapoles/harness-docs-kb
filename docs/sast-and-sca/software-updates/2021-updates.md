---
title: "2021-updates"
path: /sast-and-sca/software-updates/2021-updates.md
depth: 2
in_degree: 2
out_degree: 22
images_b64: 0
---
## 14 DecemberDirect link to heading(id-14-december)

This is an update regarding Qwiet AI by Harness and [CVE-2021-44228](https://nvd.nist.gov/vuln/detail/CVE-2021-44228), the critical vulnerability in the Log4j 2 library that allows unauthenticated remote code execution.

Shortly after the announcement of this vulnerability, we added [CVE-2021-44228](https://nvd.nist.gov/vuln/detail/CVE-2021-44228) to our database. Additionally, our engineering and operations teams have audited and patched up all vulnerable code and systems within our infrastructure. We began this process on Friday and completed the work over the weekend.

We have not detected any attempts to exploit this vulnerability against our systems. We continue to monitor the situation closely.

## 30 NovemberDirect link to heading(id-30-november)

**Highlights:** Kotlin support, scan details for applications, and automatic detection of Git branch names

### What’s newDirect link to heading(whats-new)
- **Kotlin:** We are pleased to announce beta support for Android applications written in [Kotlin](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/kotlin.md).
- **Scan details for applications:** As part of your scan results, Qwiet now [displays detailed information](../../sast-and-sca/prezero/ui/application-details/findings.md) about the analysis, including the version ID, size of your application/lines of code, the token used to authenticate with Qwiet and begin the scan, and the specific parameters provided.
- **Automatic detection of Git branch names:** When running `sl analyze`, you can provide the name of your branch so that your results are easily identifiable. However, if you’re working with Git, Qwiet now [detects the name of your Git branch automatically and uses it](../../sast-and-sca/cli/reference/analyze.md).

## 20 OctoberDirect link to heading(id-20-october)

**Highlights:** updates to `sl analyze`, adding `sl remediation`, and Dashboard and application summary refresh

### What's newDirect link to heading(whats-new-1)
- **Modifying the severity of findings:** We have deprecated the `sl modify-findings` command, which had been used by administrators to change the severity of findings after code analysis based on pre-defined rules. Now, Qwiet automatically performs this action [as part of the `sl analyze` invocation if you have modification rules defined](../../sast-and-sca/prezero/customization/config-file.md).
- **Suppressing findings:** Our `sl remediation` feature allow you to suppress findings identified by Qwiet based on patterns you define.
- **Dashboard:** We are pleased to announce that we have released a refresh of the Qwiet Dashboard. In addition to new styling, you will see:
 - Detailed findings counts, including reachable/unreachable OSS vulnerabilities, secrets, and insights \(for JavaScript users\)
 - Scan details, including the name of the Git branch and timestamps
 - The ability to create an app group via the Dashboard \(previously, you could only do so using the Qwiet CLI\)
- **Application summary view:** In addition to refreshing the Dashboard, we have revamped the application summary view.

**AWS Marketplace:** Qwiet AI by Harness is now available on the [AWS Marketplace](https://blog.shiftleft.io/shiftleft-core-on-aws-marketplace-18c6bbc98745). AWS users now have an additional option for procuring Qwiet.

## 1 SeptemberDirect link to heading(id-1-september)

**Highlights:** SCA for JavaScript, sending build rule notifications to Jira, and the org owner role

### What's NewDirect link to heading(whats-new-2)
- **SCA for JavaScript:** We're pleased to announce that Qwiet now identifies [open-source vulnerabilities](../../sast-and-sca/prezero/oss-vulnerabilities.md) when scanning JavaScript applications.
- **Send build rule information to Jira:** The [check-analysis command](../../sast-and-sca/cli/reference/check-analysis-v2.md) now accepts the `--create-jira-issues` flag. When using this flag, Qwiet will send findings that fail your build rules to [Jira](../../sast-and-sca/prezero/integrations/jira.md), where Jira will create issues for those findings.
- **Org Owner role:** We've added the [org owner role](../../sast-and-sca/prezero/users/management.md) to Qwiet. The org owner is presumed to be the person creating the Qwiet org, but you can change this if desired. Org owners are automatically assigned super user privileges.

## 15 AugustDirect link to heading(id-15-august)

**Highlights:** RBAC and C\# updates

### What's NewDirect link to heading(whats-new-3)

**C\#:** We’re pleased to announce that [our C\# analysis engine](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md) now supports the use of lambda and local functions.

**RBAC:** We’ve added [detailed tables to our RBAC documentation](../../sast-and-sca/prezero/users/permissions.md) that clarify the specific rights and privileges granted to each of the roles available.

## 31 JulyDirect link to heading(id-31-july)

**Highlights**: C\# 9/.NET 5, access tokens for CI integrations

### What's NewDirect link to heading(whats-new-4)
- **C\# 9/.NET 5:** We’re pleased to announce that we now [support apps written in C\# 9 and the .NET 5 runtime environment](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md).
- **CI Access Tokens:** We’ve added the ability to [create access tokens with the role of CI](../../sast-and-sca/prezero/integrations/tokens.md) for use with your Qwiet integrations, such as Jenkins, CircleCI, etc. Super admins can create these tokens, which belong to the organization \(not the super admin\), and invalidate and regenerate the tokens as needed.

## 15 JulyDirect link to heading(id-15-july)

**Highlights:** role-based access control \(RBAC\), updated C\# support

### What's NewDirect link to heading(whats-new-5)
- **Role-Based Access Control \(RBAC\):** Qwiet now features [role-based access control](../../sast-and-sca/prezero/users/rbac.md), which allows you to assign permissions to users based on their role within an organization or a team, instead of individually. This approach is more straightforward and less error-prone.
- **C\# Applications Support:** We have updated Qwiet to [support more recent versions](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/c-sharp.md) of the .NET Framework and .NET Core in your runtime and build environments.

## 28 MayDirect link to heading(id-28-may)

**Highlights:** new Python deep analyzer in Qwiet AI by Harness and addition of the Qwiet plugin for Jira to the Atlassian Marketplace

### What's NewDirect link to heading(whats-new-6)
- **Python deep analyzer for Qwiet AI by Harness:** We’ve updated Qwiet AI by Harness to use the CPG deep analyzer to analyze applications written in Python. See our [blog announcement](https://blog.shiftleft.io/static-analysis-of-python-applications-db4ff01c8065) for under-the-hood information, and review our [documentation](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/python.md) on scanning your Python applications.
- **Qwiet Plugin for Jira:** Our plugin, which allows you to use Jira to help manage vulnerabilities identified, is now available on the [Atlassian Marketplace](https://marketplace.atlassian.com/apps/1223034/shiftleft).

## 15 AprilDirect link to heading(id-15-april)

**Highlights:** Qwiet AI by Harness \(including Intelligent SCA and developer education tools\), added support for apps using Vue.js, and GitLab tutorial updates

### What's NewDirect link to heading(whats-new-7)
- **Qwiet AI by Harness:** You’ll notice a bit of new terminology on our website, specifically [Qwiet AI by Harness](https://www.shiftleft.io/nextgen-static-analysis/), which is our code security platform leveraging our Code Property Graph to offer you next-generation SAST, secrets detection, insights, Intelligent SCA, and developer education\! Read more about each aspect of our platform [on our blog](https://blog.shiftleft.io/announcing-shiftleft-core-a-code-security-platform-402e3aa957db).
- **Intelligent SCA:** We’ve released [Intelligent SCA](../../sast-and-sca/prezero/oss-vulnerabilities.md), which allows you to identify vulnerabilities introduced into your application via third-party libraries, SDKs, APIs, and so on, then prioritize them based on whether they can be easily exploited or not.
- **Developer Education:** We are pleased to announce two new learning resources. The first is [Qwiet Learn](https://go.shiftleft.io/learn), where you can go to learn about OWASP vulnerabilities and how you can go about mitigating them using Qwiet AI by Harness. In addition to free learning modules, you’ll find tips and tricks for managing your AppSec process, an invitation to our Discord community, and webinars \(both recorded and live\) focusing on advanced concepts.
The second is a built-in **Security Training** feature, where you can access a training module. Whenever you open up the Vulnerability Detail panel, you’ll see a link that takes you to a tutorial that’s relevant to the finding \(for example, the command injection vulnerability leads you to a module on what a command injection is and how you might handle this type of vulnerability\).
- **Vue.js Support:** We have added [full support for the Vue.js framework](../../sast-and-sca/prezero/static-analysis-sast/analyzing-applications/javascript.md), and we offer a [sample application](https://github.com/ShiftLeftSecurity/shiftleft-vue-demo) featuring this framework for your review.
- **GitLab Tutorial Update:** We’ve updated and simplified the configuration files required to integrate Qwiet AI by Harness into your [GitLab integration](../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/gitlab.md).

## 1 MarchDirect link to heading(id-1-march)

**Highlights:** Updates to the Qwiet CLI tool, new documentation, and security tutorials fresh on the blog

### What’s NewDirect link to heading(whats-new-8)
- We’ve added two commands to the Qwiet CLI tool:
 - The [`sl subscription` command](../../sast-and-sca/cli/reference/subscription.md) allows you to return information about your Qwiet subscriptions, including when they’re valid, as well as what your current usage and maximum usage levels are
 - The [`sl count-lines` command](../../sast-and-sca/cli/reference/count-lines.md) command allows you to count the number of lines in a directory, which helps you determine if the workstation on which you’re running Qwiet AI by Harness has sufficient resources to support the scan
- We’ve made a series of updates to our Documentation that you may find helpful:
 - [Policies](../../sast-and-sca/prezero/customization/policies/about-policies.md) are powerful tools that allow you to describe the data and methods in your application, as well as how they relate to each other. This information enhances the code property graph generated, which is helpful to Qwiet AI by Harness for returning higher-level conclusions and relevant security findings. To help you get started, we have added several tutorials on working with [custom policies](../../sast-and-sca/prezero/customization/policies/custom-policies.md).
 - We’ve added a [troubleshooting guide](../../sast-and-sca/prezero/tutorials/troubleshooting.md) that you may find helpful if you ever run into any issues working with Qwiet AI by Harness.

| [Previous 2022](../../sast-and-sca/software-updates/2022-updates.md) | [Next 2020](../../sast-and-sca/software-updates/2020-updates.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.