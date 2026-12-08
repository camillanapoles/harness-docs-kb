---
title: "cannot-enable-dinghy-to-proceed-with-github-pull-request-validations"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/cannot-enable-dinghy-to-proceed-with-github-pull-request-validations.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Customers would like for Dinghy to receive the pull request from GitHub to make a change to a pipeline, run it through a Validation Process to see if it passes or if there are any errors, and have that provided back to GitHub so that the report can be reviewed, and then approved. Once it is approved, then it can be executed.

### PrerequisitesDirect link to heading(prerequisites)

Armory 2.21.x \+

### InstructionsDirect link to heading(instructions)

The PR Validation and Processing has been added according to the following change: [https://docs.armory.io/docs/release-notes/rn-armory-spinnaker/armoryspinnaker\_v2-21-0/\#dinghy---22062211](https://docs.armory.io/docs/release-notes/rn-armory-spinnaker/armoryspinnaker_v2-21-0/#dinghy---22062211) \*\*feat\(prvalidation\): repository processing and PR validations \(\#241\)\*\*The feature is detailed in the following documentation, including steps for enabling Mandatory PR validation[https://docs.armory.io/docs/spinnaker/install-dinghy/\#pull-request-validations](https://docs.armory.io/docs/spinnaker/install-dinghy/#pull-request-validations)Once Armory 2.21.x \+ has been installed, Dinghy will be able to process the validation workflow.

| [Previous Cannot Define EBS Volumes When Deploying Baked AMI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/cannot-define-ebs-volumes-when-deploying-baked-ami.md) | [Next Cannot overwrite images in a Knowledge Articles \(Update them or Adding an Image with Same Name\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/cannot-overwrite-images-in-a-knowledge-articles-update-them-or-adding-an-image-with-same-name.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.