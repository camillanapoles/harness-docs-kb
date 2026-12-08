---
title: "week-4"
path: /sast-and-sca/prezero/deployment/enterprise-deployment/week-4.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Week 4 tasksDirect link to heading(week-4-tasks)

**Stakeholder**

**Activity**

**Completed?**

Security champions

Identify applications that would benefit from configuration and customization of the scanning process and participate in working sessions with Qwiet

AppSec

Organize working sessions by inviting Security Champions belonging to various teams

Qwiet

Organize demos and working sessions to demonstrate build rules, configurations, and policy authorship

DevOps

Configure Git and CI platforms to make Qwiet scanning a mandatory step for pull requests and merges

Raise internal review tickets to identify any gaps or missing policies that might affect the quality of results

Collect product enhancement requests and feedback

[Download the checklist as a PDF](https://drive.google.com/drive/folders/1yyszaxbqam9Y0QsmJAVpeebSidUiqdWE?usp=sharing)

| [Previous Week 1 plan](../../../../sast-and-sca/prezero/deployment/enterprise-deployment/week-1.md) | [Next Business-as-usual \(BaU\) plan](../../../../sast-and-sca/prezero/deployment/enterprise-deployment/bau-plan.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Qwiet scans are usually configured to operate in scan-only mode during the first few weeks. However, once your teams are familiar with the functionality of the tool and its configuration, it is essential to make Qwiet a mandatory check \(along with code reviews\) to protect the application branches.

Furthermore, Qwiet is, by design, an un-opinionated platform. As such, it may not produce optimized results with the vulnerabilities assigned the correct severity level and optics based on your application risk profile.

Once you have several applications integrated with your CI/CD platforms and scanned regularly, the Qwiet team can help you tune the platform for the needs of your organization and applications by:
- Identifying and configuring the scanning rules based on your application and team needs
- Assisting with the configuration of the CI/CD pipeline to reduce scan times and unhelpful results
- Customizing policies or authoring custom policies to increase/decrease the scope of analysis
- Creating custom integration scripts

The objective of this phase is to configure and customize the platform based on the AppSec and workflow needs of your teams. We also recommend allowing users to provide feedback or enhancement requests to the product team during your working sessions.