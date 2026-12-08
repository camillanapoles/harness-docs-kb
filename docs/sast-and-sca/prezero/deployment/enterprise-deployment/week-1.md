---
title: "week-1"
path: /sast-and-sca/prezero/deployment/enterprise-deployment/week-1.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Training the security championsDirect link to heading(training-the-security-champions)

During the first few weeks, Qwiet can help organize training and demo sessions for the identified security champions and AppSec team members to help you train the trainers, easing scalability and adoption of Qwiet AI by Harness across all teams.

## Writing automation scriptsDirect link to heading(writing-automation-scripts)

Qwiet offers several [automation scripts and Terraform modules](https://github.com/ShiftLeftSecurity/field-integrations) to help you automate the deployment process. We can also provide assistance with the development of custom scripts required for a large-scale rollout.

Because automation capability varies among CI/CD platforms, we recommend creating a list of applications and the CI/CD platform with which the application is affiliated to determine the scripts you will need.

## Onboarding supportDirect link to heading(onboarding-support)

Qwiet offers support during each step of the onboarding process via the agreed-upon channels, such as email, ZenDesk, or Slack. We have also attached a list of frequently asked questions to this document. You can view a full list via our [knowledge base](https://support.shiftleft.io/hc/en-us/sections/360004508793-HowTo).

## Week 1 tasksDirect link to heading(week-1-tasks)

**Stakeholder**

**Activity**

**Completed?**

DevOps

Configure the Qwiet integration with CI/CD using integration tokens, and ensure that it is working for a few applications

AD/IAM admin

Ensure that a select number of users are added to and can log into Qwiet platform and access the UI

AppSec

Review code analysis results for the initial apps that is available in the Qwiet UI

Collect and share verbose logs with Qwiet customer success representative for troubleshooting purposes \(if applicable\)

Security champions

Allocate time for onboarding training sessions, demos, or office hours with Qwiet

Gather feedback and observations from teams to share internally and with Qwiet regarding the code analysis process

Qwiet

Organize demos, onboarding, and office hours sessions

| [Previous Planning for deployment](../../../../sast-and-sca/prezero/deployment/enterprise-deployment/planning.md) | [Next Week 4 plan](../../../../sast-and-sca/prezero/deployment/enterprise-deployment/week-4.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

During week 1, work with your Qwiet customer success representative for onboarding and to review Qwiet scan results for a few applications. The objective during the first few weeks is to produce a workflow configuration and automation scripts for various languages and application types that you can reuse to onboard additional applications in the subsequent weeks.

Ensure that suitable stakeholders, such as DevOps, the Active Directory administrator, or members of the AppSec team, are available to troubleshoot and sign-off on the appropriate onboarding activities.

For the first few weeks, you may want to operate Qwiet in a scan-only, but synchronous, mode to analyze and produce findings without affecting your build or release cadences. This can help with the introduction of a new tool without drastically changing your existing workflow.