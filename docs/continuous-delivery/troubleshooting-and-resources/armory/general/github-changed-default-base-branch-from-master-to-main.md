---
title: "github-changed-default-base-branch-from-master-to-main"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/github-changed-default-base-branch-from-master-to-main.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

[As of Oct 1st, 2020, Github has changed their \(default\) base branches from "master" to "main"](https://github.com/github/renaming) . Any new repos created by users will now use "main" as the \(default\) base branch.**Existing repos are unaffected.**

Artifacts and dinghyfiles coming from GitHub will need to be adjusted by adding additional configuration, until updates to Spinnaker are released to accommodate these changes.

### CauseDirect link to heading(cause)

GitHub should be set as a provider, for example: [Connecting Spinnaker to GitHub as an Artifact Source](https://docs.armory.io/continuous-deployment/armory-admin/artifacts-github-connect/)[Using GitHub Artifacts](https://docs.armory.io/continuous-deployment/spinnaker-user-guides/artifacts-github-use/)[Steps to Configure Github as Pipeline as Code](https://docs.armory.io/continuous-deployment/armory-admin/dinghy-enable/#steps-to-follow-to-configure-pipelines-as-code)

| [Previous Getting the IP of an EC2 Instance With Pipeline Expressions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/getting-the-ip-of-an-ec2-instance-with-pipeline-expressions.md) | [Next GitHub DinghyFiles referring to Mixed Case Applications Fail](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/github-dinghyfiles-referring-to-mixed-case-applications-fail.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.