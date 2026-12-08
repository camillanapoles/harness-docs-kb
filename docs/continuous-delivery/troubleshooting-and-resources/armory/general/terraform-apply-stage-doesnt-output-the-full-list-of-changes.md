---
title: "terraform-apply-stage-doesnt-output-the-full-list-of-changes"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/terraform-apply-stage-doesnt-output-the-full-list-of-changes.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Terraform Apply Stage only provides a summary of information when running the stage. When clicking on the console output, a full list of the changes made is not provided, and only a summary of the apply is listed

### CauseDirect link to heading(cause)

Since the release of Terraform v0.12, this output is actually expected behavior. The Terraform Apply Stage is an application of the command `terraform apply -auto-approve` When running this stage, the output matches running the same command on your computer. To check, run the above on your computer, and the following will be the output, matching what you will see in the Armory Spinnaker Console by clicking on the Pipeline, and checking the Console Output for the stage.

| [Previous Technical Support Engineers - Creating Internal Cases to Track Project Work](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/technical-support-engineers-creating-internal-cases-to-track-project-work.md) | [Next Terraform Deployment Using Armory Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/terraform-deployment-using-armory-spinnaker.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.